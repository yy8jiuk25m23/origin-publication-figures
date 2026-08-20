param(
    [ValidateSet("Codex", "TraeCN", "All")]
    [string]$Target = "All",
    [switch]$Force
)

$ErrorActionPreference = "Stop"
$SkillRoot = Split-Path -Parent $PSScriptRoot
$SkillName = Split-Path -Leaf $SkillRoot
$Destinations = @()

if ($Target -eq "Codex" -or $Target -eq "All") {
    $Destinations += Join-Path $HOME ".codex\skills\$SkillName"
}
if ($Target -eq "TraeCN" -or $Target -eq "All") {
    $Destinations += Join-Path $HOME ".trae-cn\skills\$SkillName"
}

foreach ($Destination in $Destinations) {
    if ((Test-Path -LiteralPath $Destination) -and -not $Force) {
        throw "Destination exists: $Destination. Re-run with -Force to update it."
    }
    $Parent = Split-Path -Parent $Destination
    New-Item -ItemType Directory -Force -Path $Parent | Out-Null
    if (Test-Path -LiteralPath $Destination) {
        Remove-Item -LiteralPath $Destination -Recurse -Force
    }
    Copy-Item -LiteralPath $SkillRoot -Destination $Destination -Recurse
    Write-Output "Installed $SkillName to $Destination"
}

