# 🎵 MIDI to TKL Converter v1.0.0

**Professional MIDI to TKL Converter for Neverwinter Nights 2 and OnlineSequencer**

![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)
![Python](https://img.shields.io/badge/python-3.8+-green.svg)
![License](https://img.shields.io/badge/license-MIT-orange.svg)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey.svg)

**Author:** Gaudan90

---

## 📋 Table of Contents

- [Description](#-description)
- [Features](#-features)
- [Requirements](#-requirements)
- [Installation](#-installation)
- [Quick Start](#-quick-start)
- [Usage Guide](#-usage-guide)
- [Supported Formats](#-supported-formats)
- [Advanced Features](#-advanced-features)
- [NWN2 Conversion Logic](#-nwn2-conversion-logic)
- [Examples](#-examples)
- [FAQ](#-faq)
- [Architecture](#-architecture)
- [Troubleshooting](#-troubleshooting)
- [Contributing](#-contributing)
- [License](#-license)

---

## 📖 Description

**MIDI to TKL Converter** is a professional desktop application that converts MIDI files (and audio files) into TKL (Text Keyboard Language) format, compatible with:

- **Neverwinter Nights 2 Performer System** - In-game music system
- **OnlineSequencer** - Online music sequencing platform

The application features a modern, intuitive graphical interface, multi-language support (English/Italian), and advanced capabilities such as automatic melody/accompaniment separation and intelligent note transposition.

### Why Use This Converter?

- **Automatic Transposition**: Intelligently transposes notes to fit NWN2's limited range (C1-C#3)
- **Arpeggio Detection**: Recognizes and chains arpeggiated notes automatically
- **Smart Separation**: Separates melody from accompaniment for dual-track performances
- **MIDI Preview**: Generates a preview MIDI file to test before using in-game
- **Multi-Format**: Supports MIDI and audio files (MP3, WAV, FLAC, OGG)

---

## ✨ Features

### 🎯 Core Features

- ✅ **MIDI → TKL Conversion** for NWN2 and OnlineSequencer
- ✅ **Audio → MIDI → TKL** conversion (MP3, WAV, FLAC, OGG)
- ✅ **Intelligent Auto-Transpose** for NWN2 note range (C1-C#3)
- ✅ **Automatic Melody/Accompaniment Separation**
- ✅ **Arpeggio Detection** with time tolerance
- ✅ **MIDI Preview Generation** for result testing
- ✅ **Multi-Language Support** (English/Italian)
- ✅ **Modern Flat UI** with neon accent colors

### 🔧 Technical Features

- **Automatic Tempo Calculation** with optimal multiplier (1x - 16x)
- **Chord & Simultaneous Notes Handling**
- **Compact Format** without spaces for TKL output
- **Multi-Channel MIDI Support**
- **Animated Progress Bar** during conversion
- **Detailed Error Handling** with user-friendly messages

### 🎨 User Interface

- **Scrollable Canvas** with mousewheel support
- **Resizable Window** for different screen sizes
- **Flat Button Design** with neon borders
- **Language Selector** at the top
- **Real-time Status Updates**
- **Automatic Folder Opening** after conversion

---

## 💻 Requirements

### System Requirements

- **Operating System**: Windows 10+, Linux, macOS 10.14+
- **Python**: 3.8 or higher
- **RAM**: 512 MB minimum
- **Disk Space**: 50 MB for installation

### Python Dependencies

**Required** (always installed):
- `mido>=1.3.0` - MIDI file handling
- `python-rtmidi>=1.5.8` - MIDI I/O support
- `pillow>=10.0.0` - Image processing for UI

**Optional** (for audio conversion):
- `basic-pitch` - Audio to MIDI conversion
- `tensorflow` - Machine learning backend
- `librosa` - Audio analysis

---

## 📦 Installation

### Option 1: Simple Installation (Recommended)

1. **Download** the latest release ZIP file
2. **Extract** to your preferred location
3. **Install dependencies**:

**Windows:**
```bash
cd midi_converter
pip install -r requirements.txt
```

**Linux/macOS:**
```bash
cd midi_converter
pip3 install -r requirements.txt
```

### Option 2: With Audio Support

For audio file conversion (MP3, WAV, FLAC, OGG):

```bash
pip install basic-pitch tensorflow librosa
```

**Note**: Audio conversion is optional but requires ~2GB additional download for TensorFlow.

---

## 🚀 Quick Start

### Windows

Double-click `start_converter.bat`

### Linux/macOS

```bash
chmod +x start_converter.sh
./start_converter.sh
```

### Manual Start

```bash
python -m midi_converter.main
```

---

## 📘 Usage Guide

### Step 1: Select Output Format

Choose your target platform:
- **NWN2 TKL Performer** - For Neverwinter Nights 2 in-game music
- **OnlineSequencer TKL** - For OnlineSequencer platform

### Step 2: Select Input File

Click **"📁 SELECT FILE"** and choose:
- MIDI file (`.mid`, `.midi`)
- Audio file (`.mp3`, `.wav`, `.flac`, `.ogg`) - requires basic-pitch

### Step 3: Choose Output Folder (Optional)

Click **"📂 CHANGE FOLDER"** to select a different output location.
Default: Same folder as input file.

### Step 4: Advanced Options (Optional)

**Separate Melody + Accompaniment** (NWN2 only):
- ✅ Enable: Creates 2 tracks (melody + accompaniment)
- ❌ Disable: Creates tracks by MIDI channel

### Step 5: Convert

Click **"🔄 CONVERT NOW"** and wait for completion.

### Step 6: Results

The converter creates:
- **`.tkl.txt`** - TKL file for NWN2 or OnlineSequencer
- **`.nwn2.mid`** or **`.preview.mid`** - MIDI preview file

The output folder opens automatically when done!

---

## 📄 Supported Formats

### Input Formats

| Format | Extension | Notes |
|--------|-----------|-------|
| MIDI | `.mid`, `.midi` | Standard MIDI files |
| MP3 | `.mp3` | Requires basic-pitch |
| WAV | `.wav` | Requires basic-pitch |
| FLAC | `.flac` | Requires basic-pitch |
| OGG | `.ogg` | Requires basic-pitch |

### Output Formats

| Format | Extension | Description |
|--------|-----------|-------------|
| TKL | `.tkl.txt` | Text Keyboard Language file |
| MIDI Preview | `.nwn2.mid` or `.preview.mid` | Transposed MIDI for testing |

---

## 🎓 Advanced Features

### 1. Auto-Transpose System (NWN2)

**Problem**: NWN2 Performer only supports notes from C1 to C#3 (24 to 49).

**Solution**: Intelligent transposition algorithm:

- **C3/C#3 Detection**: If C3 or C#3 already exist in the original MIDI → kept unchanged
- **C/C# Notes**: Highest C/C# becomes C3/C#3, others scale accordingly
- **Other Notes**: Lowered by 2 octaves (-24 semitones), then adjusted to range

**Examples**:
- `C6 → C3` (highest C becomes C3)
- `F4 → F2` (lowered 2 octaves)
- `A3 → A1` (lowered 2 octaves)
- `C#3 → C#3` (original, unchanged!)

### 2. Arpeggio Chain Detection

**What**: Notes that start within 100 ticks are considered part of an arpeggio chain.

**Why**: Musical arpeggios have notes slightly offset in time.

**Result**: Compact TKL output - `C1D1E1G1---` instead of `C1-D1-E1-G1-`

**Tolerance Settings**:
- Time tolerance: 100 ticks
- Duration tolerance: 50% (for chord detection)

### 3. Melody/Accompaniment Separation

**Criteria**:
- **Melody**: Higher notes, more movement, fewer chords
- **Accompaniment**: Lower notes, more chords, repetitive patterns

**Algorithm**:
- Single notes → Melody
- 3+ simultaneous notes → Accompaniment
- 2 notes → Highest to melody, lowest to accompaniment

**Output**: 2 synchronized tracks for dual instrument performance

### 4. Tempo Multiplier Calculation

**What**: Automatically calculates optimal tempo multiplier (1x to 16x)

**How**: Analyzes shortest note duration to determine timing precision

**Options**: 1, 2, 3, 4, 6, 8, 12, 16

**Why**: Balances accuracy vs. file size (max 16x for manageable TKL length)

---

## 🔬 NWN2 Conversion Logic

### Note Range

- **Minimum**: C1 (MIDI note 24)
- **Maximum**: C#3 (MIDI note 49)
- **Total**: 26 notes

### Transposition Algorithm

```
For each note:
  1. Is it C3 or C#3 originally?
     → YES: Keep unchanged
     → NO: Continue
  
  2. Is it C or C# (other octaves)?
     → YES: Apply C/C# special logic:
       - Find highest C/C# in entire MIDI
       - That note becomes C3/C#3
       - Scale all other C/C# accordingly
     → NO: Apply standard logic
  
  3. Standard logic for other notes:
     - Already in range (24-49)? → Keep unchanged
     - Out of range? → Lower by 2 octaves (-24)
     - Still out of range? → Adjust by octaves until fits
```

### Track Building

1. **Parse MIDI**: Extract all notes with timing
2. **Group Notes**: Cluster notes within 100 ticks
3. **Build Sequence**: 
   - Add rests (`-`) for gaps
   - Add note names (`C1`, `F#2`, etc.)
   - Chain arpeggios (`C1D1E1`)
4. **Format**: Compact without spaces

### Output Structure

```
# Header with tempo info
# Transposition log (if applicable)

INSTRUMENT_1
# Channel: 0, Notes: 145
TRACK_1:
C1---D1---E1---G1---C2---------

INSTRUMENT_2
# Channel: 1, Notes: 87
TRACK_1:
A1---------G1---F1---E1---

# Instructions for NWN2
```

---

## 💡 Examples

### Example 1: Simple MIDI Conversion

**Input**: `song.mid`
**Format**: NWN2 TKL Performer
**Options**: None

**Output**:
- `song_nwn2.tkl.txt` - TKL file with 1 track
- `song.nwn2.mid` - MIDI preview

**Tempo**: Calculated automatically (e.g., 480 = 120 BPM × 4x)

### Example 2: With Melody Separation

**Input**: `ballad.mid`
**Format**: NWN2 TKL Performer
**Options**: ✅ Separate Melody + Accompaniment

**Output**:
- `ballad_nwn2.tkl.txt` - TKL file with 2 tracks
  - INSTRUMENT_1: Melody
  - INSTRUMENT_2: Accompaniment
- `ballad.nwn2.mid` - MIDI preview

### Example 3: Audio Conversion

**Input**: `recording.mp3`
**Format**: NWN2 TKL Performer
**Options**: None

**Process**:
1. Audio → MIDI conversion (using basic-pitch)
2. MIDI → TKL conversion

**Output**:
- `recording_nwn2.tkl.txt`
- `recording.nwn2.mid`

### Example 4: OnlineSequencer

**Input**: `tune.mid`
**Format**: OnlineSequencer TKL
**Options**: None

**Output**:
- `tune_online.tkl.txt`
- `tune_preview.mid`

**Note**: No transposition for OnlineSequencer (supports wider range)

---

## ❓ FAQ

### General Questions

**Q: What is TKL format?**
A: TKL (Text Keyboard Language) is a text-based music notation format used by NWN2 Performer and OnlineSequencer. Example: `C1---D1E1---F1---------`

**Q: Why does my MIDI sound different after conversion?**
A: NWN2 only supports C1-C#3 (26 notes). Notes outside this range are automatically transposed, which may change the overall pitch.

**Q: Can I undo the transposition?**
A: The original MIDI file is never modified. The transposed version is saved as a separate `.nwn2.mid` file.

**Q: What's the difference between NWN2 and OnlineSequencer formats?**
A: NWN2 requires note transposition to C1-C#3 range. OnlineSequencer supports a wider range and doesn't transpose.

### Technical Questions

**Q: Why is the tempo multiplied?**
A: NWN2 Performer uses a unit-based timing system. The multiplier ensures rhythmic accuracy while keeping file size manageable.

**Q: What's the maximum file size?**
A: NWN2 tracks have a soft limit around 5000 units. The converter will warn if this is exceeded.

**Q: Can I convert multiple files at once?**
A: Currently, the GUI supports one file at a time. For batch conversion, use the Python API (see Architecture section).

**Q: Why do I need basic-pitch for audio?**
A: basic-pitch is an AI model that extracts MIDI notes from audio. It requires ~2GB download but enables MP3/WAV conversion.

### Conversion Questions

**Q: Some notes are missing after conversion. Why?**
A: Very short notes (< 1 tick) may be quantized. Try MIDI files with clearer note timing.

**Q: The tempo seems wrong in-game. How do I fix it?**
A: Use the tempo value shown in the TKL file header. Example: `# Tempo: 480` → Set NWN2 Performer to 480.

**Q: Can I manually edit the TKL file?**
A: Yes! TKL is plain text. You can add/remove notes or adjust timing. Format: note names and dashes.

**Q: What if I get "No notes found" error?**
A: Your MIDI file may be empty or use program changes only. Ensure it contains actual note events.

---

## 🏗️ Architecture

### Project Structure

```
midi_converter/
├── main.py                    # Entry point
├── start_converter.bat        # Windows launcher
├── start_converter.sh         # Linux/macOS launcher
├── requirements.txt           # Dependencies
│
├── ui/                        # User Interface
│   ├── main_window.py        # Main application window
│   ├── components.py         # Custom UI components
│   ├── styles.py             # Color themes & styling
│   └── i18n.py               # Internationalization (EN/IT)
│
├── core/                      # Business Logic
│   ├── nwn2_converter.py     # NWN2 TKL converter (502 lines)
│   ├── online_converter.py   # OnlineSequencer converter
│   └── audio_converter.py    # Audio to MIDI converter
│
└── utils/                     # Utilities
    └── midi_utils.py         # MIDI helper functions
```

### Clean Architecture Principles

- **Separation of Concerns**: UI, business logic, and utilities are separated
- **Modularity**: Each converter is independent
- **Testability**: Each module can be tested individually
- **Maintainability**: Clear structure, well-documented code

### Using as a Library

You can import and use the converters programmatically:

```python
from midi_converter.core.nwn2_converter import NWN2TKLConverter

# Convert MIDI to NWN2 TKL
converter = NWN2TKLConverter('song.mid')
tkl_file, midi_file, tempo, transposed = converter.convert_to_tkl(
    'output.tkl.txt',
    separate_melody=True
)

print(f"Tempo: {tempo}")
print(f"Transposed notes: {transposed}")
```

---

## 🔧 Troubleshooting

### Installation Issues

**Problem**: `pip install` fails
**Solution**: 
- Ensure Python 3.8+ is installed: `python --version`
- Upgrade pip: `pip install --upgrade pip`
- Use `pip3` instead of `pip` on Linux/macOS

**Problem**: `ImportError: No module named 'mido'`
**Solution**: 
- Dependencies not installed. Run: `pip install -r requirements.txt`

**Problem**: Audio conversion not working
**Solution**: 
- Install optional dependencies: `pip install basic-pitch tensorflow librosa`
- Note: TensorFlow is large (~2GB) and may take time to download

### Conversion Issues

**Problem**: "No notes found in MIDI file"
**Solution**:
- Check if MIDI file contains actual note events (not just program changes)
- Try a different MIDI file to verify the converter works

**Problem**: Notes sound wrong in NWN2
**Solution**:
- Verify the tempo setting in NWN2 matches the TKL file header
- Check the `.nwn2.mid` preview file to hear how it should sound

**Problem**: TKL file is too large for NWN2
**Solution**:
- Use a shorter MIDI file
- Reduce MIDI complexity (fewer simultaneous notes)
- Check for very rapid note sequences

### UI Issues

**Problem**: Window too small/large
**Solution**: 
- Resize the window - it's now resizable!
- Use mousewheel or scrollbar to navigate

**Problem**: Buttons not visible
**Solution**: 
- Update to v1.0.0 - this issue is fixed
- Try maximizing the window

**Problem**: Language doesn't change
**Solution**: 
- Select language from dropdown at top
- Language changes immediately (no restart needed)

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

### Reporting Bugs

1. Check if the bug is already reported in Issues
2. Provide detailed information:
   - Operating system and version
   - Python version
   - Steps to reproduce
   - Error messages (if any)
   - Sample MIDI file (if relevant)

### Suggesting Features

1. Open an issue with the `enhancement` label
2. Describe the feature and use case
3. Explain how it would improve the converter

### Code Contributions

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Make your changes (follow existing code style)
4. Test thoroughly
5. Commit: `git commit -m 'Add amazing feature'`
6. Push: `git push origin feature/amazing-feature`
7. Open a Pull Request

### Development Setup

```bash
# Clone repository
git clone https://github.com/yourusername/midi-tkl-converter.git
cd midi-tkl-converter

# Install dependencies
pip install -r requirements.txt

# Run application
python -m midi_converter.main
```

---

## 📜 License

This project is licensed under the MIT License.

```
MIT License

Copyright (c) 2025 Gaudan90

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## 👤 Author

**Gaudan90**

- Professional mobile developer (Flutter, Kotlin Jetpack Compose, SwiftUI)
- Passionate about creative writing, tabletop gaming, and fantasy roleplay
- 20 years of experience managing play-by-forum RPG communities
- Head Dungeon Master for BGTSCC Neverwinter Nights 2 community

---

## 🙏 Acknowledgments

- **Neverwinter Nights 2** community for the Performer system
- **OnlineSequencer** for the music sequencing platform
- **Mido library** for excellent MIDI handling in Python
- **basic-pitch** for AI-powered audio to MIDI conversion
- All users who provided feedback and suggestions

---

## 📞 Support

For support, questions, or feedback:

- Open an issue on GitHub
- Check the [FAQ](#-faq) section
- Review [Troubleshooting](#-troubleshooting) guide

---

## 🗺️ Roadmap

Future features under consideration:

- [ ] Batch conversion (multiple files)
- [ ] Custom note range configuration
- [ ] Real-time MIDI preview playback
- [ ] Tempo curve adjustment
- [ ] Custom transposition rules
- [ ] Export to other formats (MusicXML, ABC notation)
- [ ] Cloud save/load of converted files
- [ ] Community sharing platform

---

## 📊 Version History

### v1.0.0 (Current)
- ✨ Initial release
- ✅ NWN2 TKL Performer support
- ✅ OnlineSequencer support
- ✅ Intelligent auto-transpose
- ✅ Melody/accompaniment separation
- ✅ Audio file conversion
- ✅ Multi-language support (EN/IT)
- ✅ Modern flat UI design
- ✅ Scrollable, resizable interface
- ✅ Progress bar and status updates

---

**Made with ❤️ for the NWN2 and music community**

**Enjoy creating music in Neverwinter Nights 2!** 🎵✨
