@echo off
title Promptless Backend Server
color 0A

echo ========================================
echo Starting Promptless Backend Server
echo ========================================
echo.

echo Checking Ollama status...
curl -s http://localhost:11434/api/tags >nul 2>&1
if errorlevel 1 (
    echo [WARNING] Ollama is not running!
    echo.
    echo Please start Ollama in another terminal:
    echo   ollama serve
    echo.
    echo Press any key to continue anyway...
    pause >nul
) else (
    echo [OK] Ollama is running
)

echo.
echo Activating virtual environment...
cd backend
call venv\Scripts\activate.bat

echo.
echo Starting FastAPI server...
echo Backend will run on: http://localhost:8000
echo API docs available at: http://localhost:8000/docs
echo.
echo Press Ctrl+C to stop the server
echo ========================================
echo.

python run.py

pause
