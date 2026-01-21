"""
MIDI Utilities
Common functions for MIDI manipulation
"""

# Note names
NOTE_NAMES = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']

# NWN2 note range
MIN_NOTE = 24  # C1
MAX_NOTE = 49  # C#3


def midi_note_to_name(note_number):
    """
    Convert MIDI note number to name
    
    Args:
        note_number: MIDI note (0-127)
        
    Returns:
        Note name (e.g., "C4", "F#2") or None if invalid
        
    Examples:
        >>> midi_note_to_name(60)
        'C4'
        >>> midi_note_to_name(49)
        'C#3'
    """
    if note_number < 0 or note_number > 127:
        return None
    
    note_class = note_number % 12
    octave = (note_number // 12) - 1
    
    return f"{NOTE_NAMES[note_class]}{octave}"


def note_name_to_midi(note_name):
    """
    Convert note name to MIDI number
    
    Args:
        note_name: Note name (e.g., "C4", "F#2")
        
    Returns:
        MIDI note number (0-127) or None if invalid
        
    Examples:
        >>> note_name_to_midi("C4")
        60
        >>> note_name_to_midi("C#3")
        49
    """
    try:
        # Parse note name
        if '#' in note_name:
            note = note_name[:-1]
            octave = int(note_name[-1])
        elif 'b' in note_name:
            # Flat notes
            note_base = note_name[0]
            octave = int(note_name[-1])
            # Convert flat to sharp (e.g., Db = C#)
            flat_to_sharp = {
                'Db': 'C#', 'Eb': 'D#', 'Gb': 'F#', 'Ab': 'G#', 'Bb': 'A#'
            }
            note = flat_to_sharp.get(note_name[:-1], note_base)
        else:
            note = note_name[0]
            octave = int(note_name[1:])
        
        # Find note index
        if note not in NOTE_NAMES:
            return None
        
        note_index = NOTE_NAMES.index(note)
        midi_number = (octave + 1) * 12 + note_index
        
        return midi_number if 0 <= midi_number <= 127 else None
        
    except (ValueError, IndexError, KeyError):
        return None


def is_valid_note_range(note_number):
    """
    Check if note is in NWN2 valid range (C1-C#3)
    
    Args:
        note_number: MIDI note number
        
    Returns:
        True if in range, False otherwise
    """
    return MIN_NOTE <= note_number <= MAX_NOTE


def transpose_note(note_number, semitones):
    """
    Transpose note by semitones
    
    Args:
        note_number: MIDI note number
        semitones: Number of semitones (positive or negative)
        
    Returns:
        Transposed note number (clamped to 0-127)
    """
    transposed = note_number + semitones
    return max(0, min(127, transposed))


def calculate_bpm(tempo_microseconds):
    """
    Calculate BPM from MIDI tempo
    
    Args:
        tempo_microseconds: Tempo in microseconds per quarter note
        
    Returns:
        BPM (beats per minute)
    """
    return round(60000000 / tempo_microseconds)


def format_time(ticks, ticks_per_beat, bpm):
    """
    Format MIDI ticks as time string
    
    Args:
        ticks: MIDI ticks
        ticks_per_beat: Ticks per quarter note
        bpm: Beats per minute
        
    Returns:
        Time string (e.g., "1:30.500")
    """
    beats = ticks / ticks_per_beat
    seconds = (beats / bpm) * 60
    
    minutes = int(seconds // 60)
    secs = int(seconds % 60)
    millis = int((seconds % 1) * 1000)
    
    return f"{minutes}:{secs:02d}.{millis:03d}"
