# Quick script to run build_pipeline.py
# Usage: .\run_pipeline.ps1

$env:PYTHONPATH = "$PWD\ANIME_RECOMMENDER.egg-info"
& ".\venv\Scripts\python.exe" "ANIME_RECOMMENDER.egg-info\pipeline\build_pipeline.py"

