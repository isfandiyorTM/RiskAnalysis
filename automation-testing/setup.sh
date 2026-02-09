#!/bin/bash

# Setup script for AutomationExercise Testing Framework
# This script automates the setup process

echo "=========================================="
echo "AutomationExercise Testing Framework Setup"
echo "=========================================="
echo ""

# Check Python version
echo "Checking Python version..."
python3 --version

if [ $? -ne 0 ]; then
    echo "ERROR: Python 3 is not installed!"
    echo "Please install Python 3.8 or higher and try again."
    exit 1
fi

echo ""
echo "Step 1: Creating virtual environment..."
python3 -m venv venv

echo ""
echo "Step 2: Activating virtual environment..."
source venv/bin/activate

echo ""
echo "Step 3: Installing Python dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

echo ""
echo "Step 4: Installing Playwright browsers..."
playwright install chromium

echo ""
echo "=========================================="
echo "Setup completed successfully!"
echo "=========================================="
echo ""
echo "To run tests:"
echo "  1. Activate virtual environment: source venv/bin/activate"
echo "  2. Run tests: pytest tests/"
echo "  3. Generate Allure report: allure serve allure-results"
echo ""
echo "Note: To install Allure, visit: https://docs.qameta.io/allure/"
echo ""
