@echo off
REM Batch script to run build_pipeline.py in CMD
REM This script sets up the environment and runs the build pipeline

set PYTHONPATH=D:\LLMOPS\AI Anime Recommender\ANIME_RECOMMENDER.egg-info

REM Check if virtual environment exists
if exist "venv\Scripts\python.exe" (
    venv\Scripts\python.exe "ANIME_RECOMMENDER.egg-info\pipeline\build_pipeline.py"
) else if exist ".venv\Scripts\python.exe" (
    .venv\Scripts\python.exe "ANIME_RECOMMENDER.egg-info\pipeline\build_pipeline.py"
) else (
    echo Error: Virtual environment not found. Please create one first.
    echo Run: python -m venv venv
    pause
    exit /b 1
)

pause


