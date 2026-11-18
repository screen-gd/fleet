[CmdletBinding()]
param()

# Compare upstream trees without changing Fleet's adapted copies or registry pins.
$ErrorActionPreference = 'Stop'
$fleetRoot = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..'))
$registry = Get-Content -Raw -LiteralPath (Join-Path $fleetRoot 'registry.json') | ConvertFrom-Json
$cacheRoot = Join-Path ([Environment]::GetFolderPath('UserProfile')) '.agents/fleet/upstream-cache'
$localSkills = @($registry.skills | Where-Object { $_.origin -eq 'fleet-authored' -and -not $_.upstreamReference })
$sources = @($registry.skills | ForEach-Object {
    if ($_.origin -eq 'fleet-authored' -and -not $_.upstreamReference) { return }
    if ($_.upstreamReference -notmatch '^https://github\.com/(?<repo>[^/]+/[^/]+)/blob/(?<revision>[^/]+)/(?<path>.+/SKILL\.md)$') {
        throw "Unsupported upstream reference for $($_.name): $($_.upstreamReference)"
    }
    if ($Matches.revision -ne $_.auditedUpstreamRevision) { throw "Conflicting upstream pin for $($_.name)" }
    [pscustomobject]@{
        skill = $_
        repository = $Matches.repo
        directory = $Matches.path.Substring(0, $Matches.path.Length - '/SKILL.md'.Length)
    }
})

function Invoke-Git([string[]]$Arguments) {
    $output = @(& git @Arguments 2>$null)
    if ($LASTEXITCODE -ne 0) { throw "Git failed (exit $LASTEXITCODE): git $($Arguments -join ' ')" }
    return $output
}

# These bare caches hold only upstream objects. No checkout or upstream code runs.
function Read-Tree([string]$Cache, [string]$Revision) {
    $index = @{}
    foreach ($line in (Invoke-Git @('--git-dir', $Cache, 'ls-tree', '-r', '-t', $Revision))) {
        if ($line -notmatch '^\d+ (?<type>\w+) (?<sha>[a-f0-9]+)\t(?<path>.+)$') { throw "Unexpected Git tree entry: $line" }
        $index[$Matches.path] = [pscustomobject]@{ type = $Matches.type; sha = $Matches.sha }
    }
    return ,$index
}

$results = [Collections.Generic.List[object]]::new()
foreach ($skill in $localSkills) {
    $results.Add([pscustomobject]@{
        name = $skill.name
        library = $skill.library
        status = 'local-only'
        reason = 'Fleet-authored; no upstream source.'
    })
}
$repositories = [Collections.Generic.List[object]]::new()
foreach ($group in ($sources | Group-Object repository)) {
    $repository = $group.Name
    $pending = [Collections.Generic.List[object]]::new()
    try {
        $url = "https://github.com/$repository.git"
        $cache = Join-Path $cacheRoot ($repository + '.git')
        if (-not (Test-Path -LiteralPath (Join-Path $cache 'HEAD') -PathType Leaf)) {
            New-Item -ItemType Directory -Force -Path (Split-Path $cache -Parent) | Out-Null
            Invoke-Git @('init', '--bare', '--quiet', $cache) | Out-Null
        }
        Invoke-Git @('--git-dir', $cache, 'fetch', '--quiet', '--depth=1', '--filter=blob:none', $url, 'HEAD') | Out-Null
        $head = [string](Invoke-Git @('--git-dir', $cache, 'rev-parse', 'FETCH_HEAD'))
        $latest = Read-Tree $cache $head
        $trees = @{ $head = $latest }
        $pins = @($group.Group.skill.auditedUpstreamRevision | Sort-Object -Unique)
        foreach ($pin in $pins) {
            if (-not $trees.ContainsKey($pin)) {
                # A pinned tree is immutable. Reuse a complete cached tree when
                # the host no longer reliably serves fetches of an older SHA.
                try { $trees[$pin] = Read-Tree $cache $pin }
                catch {
                    Invoke-Git @('--git-dir', $cache, 'fetch', '--quiet', '--depth=1', '--filter=blob:none', $url, $pin) | Out-Null
                    $trees[$pin] = Read-Tree $cache $pin
                }
            }
        }
        foreach ($source in $group.Group) {
            $skill = $source.skill
            $directory = $source.directory
            $base = $trees[$skill.auditedUpstreamRevision]
            $before = $base[$directory]
            $after = $latest[$directory]
            $status = if (-not $before -or $before.type -ne 'tree') { 'pin-path-missing' }
                elseif (-not $after -or -not $latest.ContainsKey("$directory/SKILL.md")) {
                    if ($skill.upstreamStatus -in @('retired', 'superseded')) { 'retained-retired' }
                    else { 'removed-or-moved' }
                }
                elseif ($before.sha -ne $after.sha) { 'update-available' }
                else { 'unchanged' }
            $paths = @(@($base.Keys) + @($latest.Keys) | Sort-Object -Unique | Where-Object {
                $_.StartsWith("$directory/", [StringComparison]::Ordinal) -and
                ($base[$_].type -eq 'blob' -or $latest[$_].type -eq 'blob') -and
                ($base[$_].sha -ne $latest[$_].sha)
            })
            $pending.Add([pscustomobject]@{
                name = $skill.name
                library = $skill.library
                repository = $repository
                status = $status
                pinnedRevision = $skill.auditedUpstreamRevision
                latestRevision = $head
                upstreamDirectory = $directory
                changedPaths = $paths
                compareUrl = "https://github.com/$repository/compare/$($skill.auditedUpstreamRevision)...$head"
            })
        }
        $newEntrypoints = @($latest.Keys | Where-Object {
            $candidate = $_
            $candidate.EndsWith('/SKILL.md', [StringComparison]::Ordinal) -and
            $candidate -match '^(skills|systems|pstack/skills)/' -and
            -not ($pins | Where-Object { $trees[$_].ContainsKey($candidate) })
        } | Sort-Object)
        $repositories.Add([pscustomobject]@{
            repository = $repository
            latestRevision = $head
            latestCommitAt = [string](Invoke-Git @('--git-dir', $cache, 'show', '-s', '--format=%cI', $head))
            newEntrypoints = $newEntrypoints
            error = $null
        })
        foreach ($result in $pending) { $results.Add($result) }
    }
    catch {
        $message = $_.Exception.Message
        $repositories.Add([pscustomobject]@{ repository = $repository; error = $message })
        foreach ($source in $group.Group) {
            $results.Add([pscustomobject]@{
                name = $source.skill.name
                library = $source.skill.library
                repository = $repository
                status = 'check-failed'
                error = $message
            })
        }
    }
}

[pscustomobject]@{
    checkedAt = [DateTimeOffset]::UtcNow.ToString('o')
    registryPath = 'registry.json'
    skillCount = @($registry.skills).Count
    upstreamSkillCount = $sources.Count
    comparison = 'Pinned upstream skill directory versus current default-branch directory, including supporting files. Fleet-authored skills are local-only. Local adaptations are not compared or replaced. Motion stubs check their catalogue source only. Copied mergedFrom sources require a separate comparison.'
    counts = @($results | Group-Object status | Sort-Object Name | ForEach-Object {
        [pscustomobject]@{ status = $_.Name; count = $_.Count }
    })
    repositories = @($repositories)
    skills = @($results)
} | ConvertTo-Json -Depth 10

if (@($results | Where-Object status -In @('check-failed', 'pin-path-missing')).Count) { exit 1 }
