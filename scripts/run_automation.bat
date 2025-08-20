@echo off
echo ========================================
echo LinkedIn AI News Automation
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.7 or higher
    pause
    exit /b 1
)

REM Check if .env exists
if not exist ".env" (
    echo ERROR: .env file not found
    echo Please copy .env.template to .env and add your credentials
    pause
    exit /b 1
)

REM Install dependencies
if exist "requirements.txt" (
    echo Installing dependencies...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ERROR: Failed to install dependencies
        pause
        exit /b 1
    )
)

echo.
echo Starting LinkedIn News Automation...
echo Press Ctrl+C to stop the automation
echo.

REM Run the automation
python -m scripts.run_automation schedule

pause