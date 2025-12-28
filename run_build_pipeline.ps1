# PowerShell script to run build_pipeline.py
# This script sets up the environment and runs the build pipeline

# Get the current directory (project root)
$projectRoot = $PSScriptRoot
if (-not $projectRoot) {
    $projectRoot = Get-Location
}

# Set PYTHONPATH to include the egg-info directory so imports work
$eggInfoPath = Join-Path $projectRoot "ANIME_RECOMMENDER.egg-info"
$env:PYTHONPATH = $eggInfoPath

Write-Host "Setting PYTHONPATH to: $eggInfoPath" -ForegroundColor Cyan

# Check if virtual environment exists and use it
if (Test-Path "venv\Scripts\python.exe") {
    Write-Host "Using virtual environment: venv" -ForegroundColor Green
    & "venv\Scripts\python.exe" "ANIME_RECOMMENDER.egg-info\pipeline\build_pipeline.py"
} elseif (Test-Path ".venv\Scripts\python.exe") {
    Write-Host "Using virtual environment: .venv" -ForegroundColor Green
    & ".venv\Scripts\python.exe" "ANIME_RECOMMENDER.egg-info\pipeline\build_pipeline.py"
} else {
    Write-Host "Warning: Virtual environment not found. Using system Python." -ForegroundColor Yellow
    Write-Host "For best results, activate your venv first or run: python -m venv venv" -ForegroundColor Yellow
    python "ANIME_RECOMMENDER.egg-info\pipeline\build_pipeline.py"
}

