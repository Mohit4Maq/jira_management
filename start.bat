@echo off
REM JIRA-Like Project Management System - Quick Start Script (Windows)

echo.
echo Starting JIRA-Like Project Management System...
echo.

REM Check if virtual environment exists
if not exist "venv\" (
    echo Creating virtual environment...
    python -m venv venv
    echo Virtual environment created
    echo.
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo Installing dependencies...
pip install -q --upgrade pip
pip install -q -r requirements.txt
echo Dependencies installed
echo.

REM Run the application
echo Launching application on http://localhost:8080
echo.
echo Press Ctrl+C to stop the server
echo ============================================
echo.

python app.py
