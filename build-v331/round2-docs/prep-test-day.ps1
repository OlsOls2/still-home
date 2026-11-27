<#
.SYNOPSIS
  One-click Testing Day preparation for Still Home v3.3.1 on a UGREEN iDX6011 Pro AI NAS.
.EXAMPLE
  .\prep-test-day.ps1 -Date 2026-12-01
  .\prep-test-day.ps1 -Date 2026-12-01 -Zone PST
#>
param(
    [Parameter(Mandatory=$true)]
    [ValidatePattern('^\d{4}-\d{2}-\d{2}$')]
    [string]$Date,

    [string]$Zone = "PST",
    [string]$BurglaryStart = "04:30",
    [string]$BurglaryEnd = "05:15",
    [string]$FloodStart = "05:45"
)

$ErrorActionPreference = "Stop"
$RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..\..")).Path
$SynSrc   = Join-Path $RepoRoot "build-v321\synthetic-library"
$Catalog  = Join-Path $RepoRoot "uliya-skill-kit\data\capability-catalog.json"
$SkillZip = Join-Path $RepoRoot "build-v331\home-inventory-claim-pack.zip"
$StageRoot = Join-Path $RepoRoot "test-day-kit-$Date"
$WorkSyn   = Join-Path $StageRoot "_build"

Write-Host "=== Still Home v3.3.1 Testing Day Prep ($Date, $Zone) ===" -ForegroundColor Cyan

if (Test-Path $StageRoot) { Remove-Item -Recurse -Force $StageRoot }
New-Item -ItemType Directory -Path $WorkSyn | Out-Null

# Copy generator scripts & photos-base into isolated work folder so git baseline stays untouched
Copy-Item (Join-Path $SynSrc "*.py") $WorkSyn
Copy-Item (Join-Path $SynSrc "photos-base") (Join-Path $WorkSyn "photos-base") -Recurse

$env:PYTHONUTF8 = "1"
$env:ULIYA_CATALOG = $Catalog
$env:STILLHOME_AS_OF = $Date
$env:STILLHOME_ZONE = $Zone
$env:STILLHOME_BURGLARY_START = $BurglaryStart
$env:STILLHOME_BURGLARY_END = $BurglaryEnd
$env:STILLHOME_FLOOD_START = $FloodStart

Push-Location $WorkSyn
try {
    Write-Host "[1/5] Generating receipts, policy, and expected.json..."
    python generate.py
    Write-Host "[2/5] Generating photos with $Date EXIF & Ghost-Gear camera/lens tags..."
    python make_photos.py
    Write-Host "[3/5] Generating golden fixtures & transcripts..."
    python make_fixtures.py
    Write-Host "[4/5] Building T31 injection fixture..."
    python build_t31.py
    Write-Host "[5/5] Verifying scorer (27/27 perfect, 42/42 flawed)..."
    $scoreOut = python score.py all
    $summary = $scoreOut | Select-Object -Last 3
    $summary | ForEach-Object { Write-Host "  $_" -ForegroundColor Green }
    if (-not ($scoreOut -match "Expected outcome.*: YES")) {
        throw "score.py all did NOT pass for $Date!"
    }
} finally {
    Pop-Location
}

# Stage drag-and-drop upload folders
$OutDir = Join-Path $WorkSyn "out"
$Canary = Join-Path $StageRoot "01-canary-upload"
$Full   = Join-Path $StageRoot "02-full-nas-upload"
$Fire   = Join-Path $StageRoot "03-fire-room-recall-T13"
$Edge   = Join-Path $StageRoot "04-edge-qa"

New-Item -ItemType Directory -Path (Join-Path $Canary "Photos\Home"), (Join-Path $Canary "Documents\Receipts"), (Join-Path $Canary "Documents\Insurance") -Force | Out-Null
# 5 canary photos (laptop primary + serial + 2 sightings + camera) + 2 receipts + policy
foreach ($p in @("IMG_0010.jpg","IMG_0011.jpg","IMG_0019.jpg","IMG_0031.jpg","IMG_0013.jpg")) {
    Copy-Item (Join-Path $OutDir "nas\Photos\Home\$p") (Join-Path $Canary "Photos\Home\$p")
}
foreach ($pat in @("r01-northgate-*.pdf","r02-lensbury-*.pdf")) {
    Get-ChildItem (Join-Path $OutDir "nas\Documents\Receipts") -Filter $pat | Copy-Item -Destination (Join-Path $Canary "Documents\Receipts")
}
Copy-Item (Join-Path $OutDir "nas\Documents\Insurance\sample-home-policy.pdf") (Join-Path $Canary "Documents\Insurance\sample-home-policy.pdf")

Copy-Item (Join-Path $OutDir "nas") $Full -Recurse
Copy-Item (Join-Path $OutDir "upload-for-T13") $Fire -Recurse
New-Item -ItemType Directory -Path $Edge -Force | Out-Null
foreach ($u in @("upload-for-T11","upload-for-T12","upload-for-T14","upload-for-T16","upload-for-T19","upload-for-T31","upload-after-T7")) {
    $srcU = Join-Path $OutDir $u
    if (Test-Path $srcU) { Copy-Item $srcU (Join-Path $Edge $u) -Recurse }
}

Copy-Item $SkillZip (Join-Path $StageRoot "home-inventory-claim-pack-v331.zip")
Copy-Item (Join-Path $PSScriptRoot "prompts-paste-sheet.md") (Join-Path $StageRoot "prompts-paste-sheet.md")
Copy-Item (Join-Path $PSScriptRoot "takes-log-template.md") (Join-Path $StageRoot "takes-log-$Date.md")
Copy-Item (Join-Path $PSScriptRoot "run-sheet-v330.md") (Join-Path $StageRoot "run-sheet.md")

Write-Host ""
Write-Host "READY! Upload kit staged at: $StageRoot" -ForegroundColor Green
Write-Host "  - Install Skill:  $StageRoot\home-inventory-claim-pack-v331.zip"
Write-Host "  - Phase 1 Canary: $Canary"
Write-Host "  - Phase 2 Full:   $Full"
Write-Host "  - Act 3 Fire:     $Fire"
Write-Host "  - Edge QA:        $Edge"
