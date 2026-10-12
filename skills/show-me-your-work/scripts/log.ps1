[CmdletBinding()]
param(
    [Parameter(Mandatory)][string]$File,
    [Parameter(Mandatory)][string]$Phase,
    [Parameter(Mandatory)][string]$Decision,
    [Parameter(Mandatory)][string]$Why,
    [Parameter(Mandatory)][string]$Evidence,
    [Parameter(Mandatory)][string]$Result
)
$ErrorActionPreference = 'Stop'
$cells = @([DateTime]::UtcNow.ToString('o'), $Phase, $Decision, $Why, $Evidence, $Result)
foreach ($cell in $cells) { if ($cell -match '[\t\r\n\x00]') { throw 'TSV cells must be one line without tabs or nulls.' } }
# A leading quote keeps spreadsheet formulas as text when the TSV is imported.
$safeCells = $cells | ForEach-Object { if ($_ -match '^[=+@-]') { "'$_" } else { $_ } }
$path = [IO.Path]::GetFullPath($File)
$encoding = [Text.UTF8Encoding]::new($false)
New-Item -ItemType Directory -Force -Path (Split-Path $path -Parent) | Out-Null
if (-not (Test-Path -LiteralPath $path)) { [IO.File]::WriteAllText($path, "ts`tphase`tdecision`twhy`tevidence`tresult`n", $encoding) }
[IO.File]::AppendAllText($path, ($safeCells -join "`t") + "`n", $encoding)
