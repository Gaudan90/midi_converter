"""
Main Entry Point
Launches the MIDI to TKL Converter GUI
"""
import sys
import tkinter as tk
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

try:
    from midi_converter.ui.main_window import ConverterApp
    GUI_AVAILABLE = True
except ImportError as e:
    GUI_AVAILABLE = False
    IMPORT_ERROR = str(e)


def main():
    """Main entry point"""
    if not GUI_AVAILABLE:
        print("=" * 60)
        print("❌ ERROR: Could not import GUI components")
        print("=" * 60)
        print(f"Error: {IMPORT_ERROR}")
        print()
        print("Make sure all dependencies are installed:")
        print("  pip install mido python-rtmidi pillow")
        print()
        print("=" * 60)
        sys.exit(1)
    
    # Create and run GUI
    root = tk.Tk()
    app = ConverterApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
