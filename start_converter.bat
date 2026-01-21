@echo off
REM MIDI to TKL Converter Launcher
REM Clean Architecture Version

echo ========================================
echo   MIDI to TKL Converter
echo   Version 6.0.2-CLEAN-ARCH
echo ========================================
echo.

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python not found!
    echo Please install Python 3.8 or higher
    echo Download from: https://www.python.org/downloads/
    pause
    exit /b 1
)

REM Check if we're in the right directory
if exist "midi_converter\main.py" (
    echo Starting GUI from parent directory...
    python -m midi_converter.main
) else if exist "main.py" (
    echo Starting GUI from midi_converter directory...
    python main.py
) else (
    echo ERROR: Could not find main.py
    echo Make sure you're running this .bat from:
    echo   - The parent directory containing 'midi_converter' folder
    echo   - OR from inside the 'midi_converter' folder
    pause
    exit /b 1
)

REM Keep window open if there was an error
if errorlevel 1 (
    echo.
    echo ========================================
    echo   ERROR: Application crashed!
    echo ========================================
    echo.
    pause
)
