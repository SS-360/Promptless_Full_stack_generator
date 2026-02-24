@echo off
echo ========================================
echo Starting Frontend
echo ========================================
echo.

cd /d "%~dp0frontend"

if not exist node_modules (
    echo ERROR: Run SETUP_WINDOWS.bat first!
    pause
    exit /b 1
)

echo.
echo Frontend: http://localhost:5173
echo.

call npm run dev
pause
