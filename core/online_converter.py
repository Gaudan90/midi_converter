"""
OnlineSequencer TKL Converter
Converts MIDI files to TKL format for OnlineSequencer
"""
import mido
from pathlib import Path


# Note names
NOTE_NAMES = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']


class MidiToTKLConverter:
    """
    Original converter for OnlineSequencer
    
    Features:
    - Standard MIDI to TKL conversion
    - Generates preview MIDI
    - Compatible with OnlineSequencer and similar systems
    """
    
    VERSION = "6.0.2-CLEAN-ARCH"
    
    @staticmethod
    def parse_midi(filename):
        """
        Parse MIDI file
        
        Returns:
            (events, song_length, ticks_per_beat)
        """
        mid = mido.MidiFile(filename)
        events = []
        
        for track in mid.tracks:
            time = 0
            for msg in track:
                time += msg.time
                if msg.type == 'note_on' and msg.velocity > 0:
                    events.append({'time': time, 'note': msg.note, 'velocity': msg.velocity,
                                 'channel': msg.channel})
        
        song_len = max((e['time'] for e in events), default=0)
        steps = (song_len // (mid.ticks_per_beat // 4)) + 1
        
        return events, steps, mid.ticks_per_beat
    
    @staticmethod
    def build_tracks(events, song_len):
        """
        Build TKL tracks from events
        
        Returns:
            Dictionary of instruments with tracks
        """
        instruments = {}
        STEPS_PER_BEAT = 4
        
        for event in events:
            channel = event['channel']
            if channel not in instruments:
                instruments[channel] = [['-' for _ in range(song_len)]]
            
            step = event['time'] // (event.get('ticks_per_beat', 480) // STEPS_PER_BEAT)
            note_name = NOTE_NAMES[event['note'] % 12]
            octave = (event['note'] // 12)
            
            for track in instruments[channel]:
                if track[step] == '-':
                    track[step] = f"{note_name}{octave}"
                    break
            else:
                new_track = ['-' for _ in range(song_len)]
                new_track[step] = f"{note_name}{octave}"
                instruments[channel].append(new_track)
        
        return instruments
    
    @staticmethod
    def write_tkl_style_midi(instruments, song_len, ticks_per_beat, output_file):
        """Generate MIDI file in TKL style"""
        mid = mido.MidiFile(ticks_per_beat=ticks_per_beat)
        track = mido.MidiTrack()
        mid.tracks.append(track)
        
        step_ticks = ticks_per_beat // 4  # STEPS_PER_BEAT = 4
        
        for step in range(song_len):
            for channel, tracks in instruments.items():
                for tr in tracks:
                    note = tr[step]
                    if note != '-':
                        # Parse note name (e.g., "C4" or "D#2")
                        if '#' in note or 'b' in note:
                            note_name = note[:-1]
                            octave = int(note[-1])
                        else:
                            note_name = note[0]
                            octave = int(note[1:])
                        
                        # Convert to MIDI note number
                        midi_note = NOTE_NAMES.index(note_name.upper()) + (octave - 1 + 1) * 12
                        
                        track.append(mido.Message(
                            'note_on', note=midi_note, velocity=64, time=0, channel=channel
                        ))
                        track.append(mido.Message(
                            'note_off', note=midi_note, velocity=0, time=step_ticks, channel=channel
                        ))
        
        mid.save(output_file)
    
    @staticmethod
    def convert(midi_file, output_dir):
        """
        Convert MIDI to OnlineSequencer TKL
        
        Args:
            midi_file: Path to MIDI file
            output_dir: Output directory
            
        Returns:
            (tkl_file, midi_file)
        """
        base_name = Path(midi_file).stem
        
        events, song_len, ticks_per_beat = MidiToTKLConverter.parse_midi(midi_file)
        instruments = MidiToTKLConverter.build_tracks(events, song_len)
        
        # Write TKL file
        tkl_file = Path(output_dir) / f"{base_name}.tkl.txt"
        
        with open(tkl_file, 'w') as f:
            f.write("# OnlineSequencer TKL Format\n\n")
            
            for channel, tracks in instruments.items():
                f.write(f"INSTRUMENT_{channel + 1}\n")
                for i, track in enumerate(tracks):
                    f.write(f"TRACK_{i + 1}: ")
                    f.write(' '.join(track))
                    f.write('\n')
                f.write('\n')
        
        # Write MIDI preview
        midi_out_file = Path(output_dir) / f"{base_name}.tkl.mid"
        MidiToTKLConverter.write_tkl_style_midi(instruments, song_len, ticks_per_beat, str(midi_out_file))
        
        return str(tkl_file), str(midi_out_file)
