[CmdletBinding()]
param(
    [ValidatePattern('^[a-z0-9-]+$')][string]$Machine = 'loq',
    [switch]$Check
)

$ErrorActionPreference = 'Stop'
$fleetRoot = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..'))
$userRoot = [Environment]::GetFolderPath('UserProfile')
$registry = Get-Content -Raw -LiteralPath (Join-Path $fleetRoot 'registry.json') | ConvertFrom-Json
$instructionSource = Get-Content -Raw -LiteralPath (Join-Path $fleetRoot 'instructions/AGENTS.md')
$routingMatch = [regex]::Match($instructionSource, '(?s)<!-- fleet:default-skills:start -->\s*(.*?)\s*<!-- fleet:default-skills:end -->')
if (-not $routingMatch.Success) { throw 'Missing default skill routing in instructions/AGENTS.md.' }
$fleetSkillPrefix = '](' + $fleetRoot.Replace('\','/') + '/skills/'
$defaultSkillRouting = $routingMatch.Groups[1].Value.Replace('](../skills/', $fleetSkillPrefix)
$profilePath = Join-Path $fleetRoot "machines/$Machine.json"
$machineProfile = Get-Content -Raw -LiteralPath $profilePath | ConvertFrom-Json
if ($env:COMPUTERNAME -ne $machineProfile.hostname) { throw "This profile is for $($machineProfile.hostname), not $env:COMPUTERNAME." }

function Assert-Inside([string]$Path, [string]$Root) {
    $resolved = [IO.Path]::GetFullPath($Path)
    $boundary = [IO.Path]::GetFullPath($Root).TrimEnd('\', '/') + [IO.Path]::DirectorySeparatorChar
    if (-not $resolved.StartsWith($boundary, [StringComparison]::OrdinalIgnoreCase)) { throw "Path leaves the allowed root: $resolved" }
    return $resolved
}

$skillNames = @($registry.skills | ForEach-Object name)
if ($skillNames.Count -ne @($skillNames | Select-Object -Unique).Count) { throw 'Duplicate registry skill names.' }
foreach ($skill in $registry.skills) {
    if ($skill.name -notmatch '^[a-z0-9-]+$' -or $skill.tier -notin @('S','A','B','C')) { throw 'Invalid active skill.' }
    $source = Assert-Inside (Join-Path $fleetRoot "skills/$($skill.name)") $fleetRoot
    if (-not (Test-Path -LiteralPath (Join-Path $source 'SKILL.md') -PathType Leaf)) { throw "Missing skill: $($skill.name)" }
}

$backupRoot = Join-Path $userRoot ('.agents/skill-backups/Fleet/' + (Get-Date -Format 'yyyyMMdd-HHmmss-fff'))
$backupRoot = Assert-Inside $backupRoot $userRoot
$linked = 0
$backedUp = 0
$errorsFound = [Collections.Generic.List[string]]::new()

function Save-Existing([string]$Path, [string]$RelativeName) {
    $checkedPath = Assert-Inside $Path $userRoot
    $backupPath = Assert-Inside (Join-Path $backupRoot $RelativeName) $backupRoot
    New-Item -ItemType Directory -Force -Path (Split-Path $backupPath -Parent) | Out-Null
    Move-Item -LiteralPath $checkedPath -Destination $backupPath
    return $backupPath
}

$rootSelections = @{}
foreach ($relativeRoot in $machineProfile.skillRoots) { $rootSelections[$relativeRoot] = @($registry.skills) }
if ($machineProfile.librarySkillRoots) {
    foreach ($library in $machineProfile.librarySkillRoots.PSObject.Properties) {
        $librarySkills = @($registry.skills | Where-Object library -EQ $library.Name)
        if (-not $librarySkills.Count) { throw "Unknown library in machine profile: $($library.Name)" }
        foreach ($relativeRoot in $library.Value) {
            $rootSelections[$relativeRoot] = @(@($rootSelections[$relativeRoot]) + $librarySkills | Where-Object { $_ } | Sort-Object name -Unique)
        }
    }
}

foreach ($relativeRoot in ($rootSelections.Keys | Sort-Object)) {
    $destinationRoot = Assert-Inside (Join-Path $userRoot $relativeRoot) $userRoot
    if (-not $Check) { New-Item -ItemType Directory -Force -Path $destinationRoot | Out-Null }
    if ((Test-Path -LiteralPath $destinationRoot) -and ((Get-Item -LiteralPath $destinationRoot).Attributes -band [IO.FileAttributes]::ReparsePoint)) { throw 'The discovery root itself must be a real directory.' }
    $backupGroup = $relativeRoot.Replace('/', '_').Replace('\', '_')
    foreach ($skill in $rootSelections[$relativeRoot]) {
        $destination = Assert-Inside (Join-Path $destinationRoot $skill.name) $destinationRoot
        $source = Assert-Inside (Join-Path $fleetRoot "skills/$($skill.name)") $fleetRoot
        $current = Get-Item -LiteralPath $destination -Force -ErrorAction SilentlyContinue
        $target = if ($current -and $current.Target) { [IO.Path]::GetFullPath([string]@($current.Target)[0]) } else { '' }
        if ($target -eq $source -and (Test-Path -LiteralPath (Join-Path $destination 'SKILL.md'))) { $linked++; continue }
        if ($Check) { $errorsFound.Add("Not linked to Fleet: $destination"); continue }
        $savedPath = $null
        if ($current) { $savedPath = Save-Existing $destination "$backupGroup/$($skill.name)"; $backedUp++ }
        try { New-Item -ItemType Junction -Path $destination -Target $source | Out-Null }
        catch {
            if ($savedPath -and -not (Test-Path -LiteralPath $destination)) { Move-Item -LiteralPath $savedPath -Destination $destination }
            throw
        }
        $linked++
    }
    # Library-specific roots retire only excluded links owned by Fleet.
    $excludedNames = if ($relativeRoot -in $machineProfile.skillRoots) { $registry.excludedNames } else {
        @($registry.excludedNames | Where-Object {
            $existing = Get-Item -LiteralPath (Join-Path $destinationRoot $_) -Force -ErrorAction SilentlyContinue
            $existing -and $existing.Target -and [IO.Path]::GetFullPath([string]@($existing.Target)[0]) -eq (Join-Path $fleetRoot "skills/$_")
        })
    }
    foreach ($name in $excludedNames) {
        if ($name -notmatch '^[a-z0-9-]+$' -or $name -in $skillNames) { throw 'Invalid excluded name.' }
        $path = Assert-Inside (Join-Path $destinationRoot $name) $destinationRoot
        if (Get-Item -LiteralPath $path -Force -ErrorAction SilentlyContinue) {
            if ($Check) { $errorsFound.Add("Excluded skill still in discovery: $path") }
            else { Save-Existing $path "$backupGroup/excluded/$name" | Out-Null; $backedUp++ }
        }
    }
}

$machinePathRouting = ''
if ($machineProfile.projectRepositoryRoot) {
    if (-not [IO.Path]::IsPathRooted($machineProfile.projectRepositoryRoot)) { throw "projectRepositoryRoot must be an absolute path for $($machineProfile.name)." }
    $machineProjectRoot = [IO.Path]::GetFullPath($machineProfile.projectRepositoryRoot).Replace('\','/')
    $machinePathRouting = "Machine-specific paths: project repositories live in $machineProjectRoot, and Fleet lives at $($fleetRoot.Replace('\','/')). These paths override other-machine paths in the shared preferences.`n`n"
}
$instructionText = "Read and follow $($fleetRoot.Replace('\','/'))/instructions/AGENTS.md for Screen's working preferences and service routing.`nFor managed skill use or maintenance, read $($fleetRoot.Replace('\','/'))/docs/agents/skill-runtime.md.`n`n$machinePathRouting$defaultSkillRouting`n"
foreach ($relativeFile in $machineProfile.instructionFiles) {
    $path = Assert-Inside (Join-Path $userRoot $relativeFile) $userRoot
    $existingText = if (Test-Path -LiteralPath $path) { Get-Content -Raw -LiteralPath $path } else { '' }
    if ($existingText -eq $instructionText) { continue }
    if ($Check) { $errorsFound.Add("Generated instructions differ: $path"); continue }
    if (Test-Path -LiteralPath $path) { Save-Existing $path ('instructions/' + $relativeFile.Replace('/', '_').Replace('\', '_')) | Out-Null; $backedUp++ }
    New-Item -ItemType Directory -Force -Path (Split-Path $path -Parent) | Out-Null
    Set-Content -LiteralPath $path -Value $instructionText -NoNewline -Encoding utf8
}

if ($errorsFound.Count) { throw ($errorsFound -join "`n") }
Write-Output "Verified $($skillNames.Count) skills at $linked discovery paths on $Machine."
if ($backedUp) { Write-Output "Backed up $backedUp prior paths under $backupRoot" }
if (-not $Check) {
    $stateDirectory = Join-Path $userRoot '.agents/fleet'
    New-Item -ItemType Directory -Force -Path $stateDirectory | Out-Null
    @{ repo = $fleetRoot; machine = $Machine; skillCount = $skillNames.Count; linkedPaths = $linked; backupPath = if ($backedUp) { $backupRoot } else { $null }; updatedAt = [DateTime]::UtcNow.ToString('o') } | ConvertTo-Json | Set-Content -LiteralPath (Join-Path $stateDirectory 'installed.json') -Encoding utf8
}
