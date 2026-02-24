@echo off
echo ========================================
echo Promptless Website Generator Setup
echo Local LLM Edition with Ollama
echo ========================================
echo.

echo Step 1: Checking Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python not found!
    echo Please install Python 3.9+ from https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation.
    pause
    exit /b 1
)
echo [OK] Python found

echo.
echo Step 2: Checking Node.js...
node --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Node.js not found!
    echo Please install Node.js 18+ from https://nodejs.org/
    pause
    exit /b 1
)
echo [OK] Node.js found

echo.
echo Step 3: Checking Ollama...
ollama --version >nul 2>&1
if errorlevel 1 (
    echo [WARNING] Ollama not found!
    echo.
    echo Ollama is REQUIRED for local LLM models.
    echo.
    echo Please install Ollama:
    echo   Option 1: Download from https://ollama.ai/download
    echo   Option 2: Run: winget install Ollama.Ollama
    echo.
    echo After installing Ollama, run this setup again.
    pause
    exit /b 1
)
echo [OK] Ollama found

echo.
echo Step 4: Checking Ollama models...
ollama list >nul 2>&1
if errorlevel 1 (
    echo [INFO] No models found or Ollama not running
    echo.
    echo To download a model, run ONE of these commands:
    echo   ollama pull qwen2.5-coder:14b    (Recommended, 8GB)
    echo   ollama pull llama3.2:3b          (Fast, 2GB)
    echo   ollama pull llama3.1:8b          (Strong, 5GB)
    echo   ollama pull gemma2:9b            (Balanced, 5GB)
    echo.
) else (
    echo [OK] Ollama models available
)

echo.
echo Step 5: Setting up Backend...
cd backend
if not exist venv (
    echo Creating virtual environment...
    python -m venv venv
)

echo Activating virtual environment...
call venv\Scripts\activate.bat

echo Installing Python dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo [ERROR] Failed to install dependencies
    pause
    exit /b 1
)
echo [OK] Backend setup complete

cd ..

echo.
echo Step 6: Setting up Frontend...
cd frontend
echo Installing Node.js dependencies...
call npm install
if errorlevel 1 (
    echo [ERROR] Failed to install dependencies
    pause
    exit /b 1
)
echo [OK] Frontend setup complete

cd ..

echo.
echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo NEXT STEPS:
echo.
echo 1. Start Ollama (in a new terminal):
echo    ollama serve
echo.
echo 2. Start Backend (double-click):
echo    START_BACKEND.bat
echo.
echo 3. Start Frontend (double-click):
echo    START_FRONTEND.bat
echo.
echo 4. Open browser:
echo    http://localhost:5173
echo.
echo TIP: If you haven't downloaded a model yet, run:
echo    ollama pull qwen2.5-coder:14b
echo.
echo ========================================
pause
