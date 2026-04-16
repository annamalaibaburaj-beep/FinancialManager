@echo off
REM Financial Advisor - Quick Start Script for Windows

echo.
echo ============================================
echo   Financial Advisor - Quick Start
echo ============================================
echo.

REM Check if virtual environment exists
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Check if requirements are installed
pip show flask > nul 2>&1
if errorlevel 1 (
    echo Installing dependencies...
    pip install -r requirements.txt
)

REM Check for .env file
if not exist ".env" (
    echo.
    echo WARNING: .env file not found!
    echo Please create .env file with your OpenAI API key:
    echo.
    echo OPENAI_API_KEY=your-api-key-here
    echo.
    pause
)

REM Ask user which interface to run
echo.
echo Choose interface:
echo 1 - Web Interface (http://localhost:5000)
echo 2 - Command Line Interface
echo.
set /p choice="Enter your choice (1 or 2): "

if "%choice%"=="1" (
    echo.
    echo Starting Financial Advisor Web Interface...
    echo Opening browser...
    start http://localhost:5000
    python app.py
) else if "%choice%"=="2" (
    echo.
    echo Starting Financial Advisor CLI...
    python cli.py
) else (
    echo Invalid choice. Exiting.
    pause
    exit /b 1
)

pause
