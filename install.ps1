param(
    [string]$TargetRoot = (Join-Path $HOME ".gemini\config")
)

$ErrorActionPreference = "Stop"
$RepoRoot = $PSScriptRoot
$SkillsSrc = Join-Path $RepoRoot "skills"
$SkillsDst = Join-Path $TargetRoot "skills"
$SharedSrc = Join-Path $RepoRoot "shared"
$SharedDst = Join-Path $TargetRoot "shared"

New-Item -ItemType Directory -Path $SkillsDst -Force | Out-Null
New-Item -ItemType Directory -Path $SharedDst -Force | Out-Null

Get-ChildItem -Path $SkillsSrc -Directory | ForEach-Object {
    $dest = Join-Path $SkillsDst $_.Name
    Copy-Item -Path $_.FullName -Destination $SkillsDst -Recurse -Force
    Write-Host "Installed skill: $($_.Name) -> $dest"
}

Copy-Item -Path (Join-Path $SharedSrc "knowledge-engine") -Destination $SharedDst -Recurse -Force
Write-Host "Installed shared/knowledge-engine -> $(Join-Path $SharedDst 'knowledge-engine')"
Write-Host "Done. All skills and shared knowledge-engine are ready."
