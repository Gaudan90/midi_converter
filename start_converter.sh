#!/bin/bash
# MIDI to TKL Converter Launcher
# Clean Architecture Version

echo "========================================"
echo "  MIDI to TKL Converter"
echo "  Version 6.0.2-CLEAN-ARCH"
echo "========================================"
echo ""

# Check if Python is available
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 not found!"
    echo "Please install Python 3.8 or higher"
    exit 1
fi

# Check if we're in the right directory
if [ -f "midi_converter/main.py" ]; then
    echo "Starting GUI from parent directory..."
    python3 -m midi_converter.main
elif [ -f "main.py" ]; then
    echo "Starting GUI from midi_converter directory..."
    python3 main.py
else
    echo "ERROR: Could not find main.py"
    echo "Make sure you're running this script from:"
    echo "  - The parent directory containing 'midi_converter' folder"
    echo "  - OR from inside the 'midi_converter' folder"
    exit 1
fi

# Check exit status
if [ $? -ne 0 ]; then
    echo ""
    echo "========================================"
    echo "  ERROR: Application crashed!"
    echo "========================================"
    echo ""
    read -p "Press Enter to exit..."
fi
