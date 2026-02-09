@echo off
REM Setup script for AutomationExercise Testing Framework (Windows)

echo ==========================================
echo AutomationExercise Testing Framework Setup
echo ==========================================
echo.

REM Check Python version
echo Checking Python version...
python --version

if %errorlevel% neq 0 (
    echo ERROR: Python 3 is not installed!
    echo Please install Python 3.8 or higher and try again.
    pause
    exit /b 1
)

echo.
echo Step 1: Creating virtual environment...
python -m venv venv

echo.
echo Step 2: Activating virtual environment...
call venv\Scripts\activate.bat

echo.
echo Step 3: Installing Python dependencies...
python -m pip install --upgrade pip
pip install -r requirements.txt

echo.
echo Step 4: Installing Playwright browsers...
playwright install chromium

echo.
echo ==========================================
echo Setup completed successfully!
echo ==========================================
echo.
echo To run tests:
echo   1. Activate virtual environment: venv\Scripts\activate
echo   2. Run tests: pytest tests/
echo   3. Generate Allure report: allure serve allure-results
echo.
echo Note: To install Allure on Windows, use: scoop install allure
echo       Or visit: https://docs.qameta.io/allure/
echo.
pause
