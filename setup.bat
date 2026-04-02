@echo off
echo ================================================
echo  Passive Clone Systems - Content Machine Setup
echo ================================================
echo.

REM Check Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed.
    echo Please download and install Python from https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation.
    pause
    exit /b 1
)

echo Python found. Setting up...
echo.

REM No extra packages needed — uses only Python standard library
echo All dependencies are built into Python. No extra installs needed!
echo.

REM Create outputs folder
if not exist "outputs" mkdir outputs
echo Created outputs folder.
echo.

echo ================================================
echo  Setup complete!
echo ================================================
echo.
echo To generate today's content, run:
echo   python generate_carousel.py
echo.
echo Your slides and captions will be saved to:
echo   outputs\daily-content\[today's date]\
echo.
pause
