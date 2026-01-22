"""
NWN2 TKL Converter
Converts MIDI files to TKL format for Neverwinter Nights 2
EXACT 1:1 COPY from original midi_to_tkl_gui_stunning.py
"""
import mido
from collections import defaultdict
from pathlib import Path
import os
import sys


# Note names
NOTE_NAMES = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']


# TKL Output Translations - EMBEDDED
TKL_TRANSLATIONS = {
    'en': {
        'tkl_header': 'MIDI to NWN2 TKL Conversion',
        'tkl_tempo': 'Tempo: {tempo} (BPM: {bpm}, Multiplier: x{mult})',
        'tkl_separation': 'Automatic separation: Melody + Accompaniment',
        'tkl_transpose_auto': 'AUTOMATIC TRANSPOSITION: {count} notes transposed!',
        'tkl_transpose_logic': 'Logic: Lower 2 octaves (-24), then adjust to range',
        'tkl_transpose_example': 'A3→A1, F4→F2, F5→F2, C6→C3, D6→D2',
        'tkl_and_other': '... and {count} more notes',
        'tkl_melody': 'Main melody',
        'tkl_accompaniment': 'Accompaniment',
        'tkl_channel': 'Channel: {channel}, Notes: {count}',
        'tkl_notes_count': 'Notes: {count}',
        'tkl_instructions': 'NWN2 INSTRUCTIONS',
        'tkl_instr_1': '1. Set TEMPO to: {tempo}',
        'tkl_instr_2': '2. Copy each TRACK_X into the performer Write window',
        'tkl_instr_3': '3. Use different instruments for each INSTRUMENT_X',
        'tkl_range': 'Supported note range: C1 to C#3 (26 notes total)',
        'tkl_auto_transposed': 'Notes outside range were automatically transposed!',
        'tkl_format': 'FORMAT: Compact without spaces (e.g.: C#3--------F2------)',
        'tkl_format_benefit': 'Saves space compared to spaced format',
    },
    'it': {
        'tkl_header': 'Conversione MIDI → NWN2 TKL',
        'tkl_tempo': 'Tempo: {tempo} (BPM: {bpm}, Moltiplicatore: x{mult})',
        'tkl_separation': 'Separazione automatica: Melodia + Accompagnamento',
        'tkl_transpose_auto': 'TRASPOSIZIONE AUTOMATICA: {count} note trasposte!',
        'tkl_transpose_logic': 'Logica: Abbassa 2 ottave (-24), poi aggiusta nel range',
        'tkl_transpose_example': 'A3→A1, F4→F2, F5→F2, C6→C3, D6→D2',
        'tkl_and_other': '... e altre {count} note',
        'tkl_melody': 'Melodia principale',
        'tkl_accompaniment': 'Accompagnamento',
        'tkl_channel': 'Canale: {channel}, Note: {count}',
        'tkl_notes_count': 'Note: {count}',
        'tkl_instructions': 'ISTRUZIONI PER NWN2',
        'tkl_instr_1': '1. Imposta TEMPO a: {tempo}',
        'tkl_instr_2': '2. Copia ogni TRACK_X nella finestra \'Write\' del performer',
        'tkl_instr_3': '3. Usa strumenti diversi per ogni INSTRUMENT_X',
        'tkl_range': 'Range note supportate: C1 a C#3 (26 note totali)',
        'tkl_auto_transposed': 'Le note fuori range sono state automaticamente trasposte!',
        'tkl_format': 'FORMATO: Compatto senza spazi (es: C#3--------F2------)',
        'tkl_format_benefit': 'Risparmia spazio rispetto al formato con spazi',
    }
}


def t(key, lang='en', **kwargs):
    """Translate key for TKL output"""
    text = TKL_TRANSLATIONS.get(lang, {}).get(key, key)
    if kwargs:
        return text.format(**kwargs)
    return text


class NWN2TKLConverter:
    """Convertitore per NWN2 Performer con Auto-Transpose"""
    
    VERSION = "6.0.2-UI-FIX"  # VERIFICA VERSIONE!
    MIN_NOTE = 24
    MAX_NOTE = 49
    MAX_TRACK_LENGTH = 5000
    
    def __init__(self, midi_file):
        self.midi = mido.MidiFile(midi_file)
        self.ticks_per_beat = self.midi.ticks_per_beat
        self.notes_by_track = defaultdict(list)
        self.tempo = 500000
        self.transposed_notes = {}
        print(f"[NWN2 Converter] Versione: {self.VERSION}")  # DEBUG!
    
    def find_highest_c_or_csharp(self):
        """Trova la nota C o C# più alta in tutto il MIDI
        
        Returns:
            int: MIDI number della nota C/C# più alta, o None se non ci sono C/C#
        """
        highest = None
        
        for track_notes in self.notes_by_track.values():
            for note_data in track_notes:
                note = note_data['note']
                note_class = note % 12  # 0=C, 1=C#
                
                if note_class == 0 or note_class == 1:  # C o C#
                    if highest is None or note > highest:
                        highest = note
        
        return highest
    
    def transpose_to_range(self, note, highest_c=None):
        """Trasposizione con logica speciale per C/C#
        
        NUOVA LOGICA:
        - Se C3 o C#3 sono ORIGINALI nel MIDI → abbassali a C2/C#2
        - Se C6/C#6 vengono trasposti a C3/C#3 → lasciali C3/C#3 
        - C e C# altri: Il più alto diventa C3/C#3, gli altri scalano di conseguenza
        - Altre note: Abbassa di 2 ottave (-24), poi aggiusta nel range
        
        Args:
            note: MIDI note number
            highest_c: MIDI number del C/C# più alto (per calcolare offset)
        
        Esempi:
        - C3 originale → C2 (abbassato!)
        - C#3 originale → C#2 (abbassato!)
        - C6 → trasposto a C3 → rimane C3
        - C#6 → trasposto a C#3 → rimane C#3
        - F4 (65) → -24 = 41 → F2 ✓
        """
        original_note = note
        note_class = note % 12  # 0=C, 1=C#, 2=D, etc
        
        # NUOVA LOGICA: C3 e C#3 originali vengono abbassati di un'ottava
        if note == 48:  # C3 originale
            transposed = 36  # Abbassa a C2
            # Traccia trasposizione
            if transposed != original_note:
                original_name = self.get_note_name_for_display(original_note)
                transposed_name = self.get_note_name_for_display(transposed)
                self.transposed_notes[original_name] = transposed_name
            return transposed
            
        if note == 49:  # C#3 originale
            transposed = 37  # Abbassa a C#2
            # Traccia trasposizione
            if transposed != original_note:
                original_name = self.get_note_name_for_display(original_note)
                transposed_name = self.get_note_name_for_display(transposed)
                self.transposed_notes[original_name] = transposed_name
            return transposed
        
        # LOGICA SPECIALE per C e C# (esclusi C3/C#3 originali già gestiti sopra)
        if (note_class == 0 or note_class == 1) and highest_c is not None:
            # Il C/C# più alto deve diventare C3 (48) o C#3 (49)
            target_note = 48 if note_class == 0 else 49  # C3 o C#3
            
            # Calcola l'offset dal C/C# più alto
            offset_from_highest = highest_c - target_note
            
            # Applica lo stesso offset a questa nota
            transposed = note - offset_from_highest
            
            # Assicurati che sia nel range (ma minimo C2 per C, C#2 per C#)
            min_target = 36 if note_class == 0 else 37  # C2 o C#2
            
            while transposed > self.MAX_NOTE:
                transposed -= 12
            
            # Per C/C#: minimo C2/C#2 invece di C1/C#1
            if transposed < min_target:
                transposed = min_target
        
        else:
            # LOGICA NORMALE per altre note
            # Se già nel range, non toccare
            if self.MIN_NOTE <= note <= self.MAX_NOTE:
                return note
            
            # Abbassa di 2 ottave per default
            transposed = note - 24
            
            # Se va oltre C#3 (49), abbassa di una ottava in più
            while transposed > self.MAX_NOTE:
                transposed -= 12
            
            # Se va sotto C1 (24), alza di ottave finché rientra
            while transposed < self.MIN_NOTE:
                transposed += 12
        
        # Traccia trasposizione
        if transposed != original_note:
            original_name = self.get_note_name_for_display(original_note)
            transposed_name = self.get_note_name_for_display(transposed)
            self.transposed_notes[original_name] = transposed_name
        
        return transposed
    
    def midi_note_to_name(self, note):
        if note < self.MIN_NOTE or note > self.MAX_NOTE:
            note = self.transpose_to_range(note, highest_c=getattr(self, 'highest_c', None))
            
        octave = (note // 12) - 1
        note_name = NOTE_NAMES[note % 12]
        return f"{note_name}{octave}"
    
    def get_note_name_for_display(self, midi_note):
        octave = (midi_note // 12) - 1
        note_name = NOTE_NAMES[midi_note % 12]
        return f"{note_name}{octave}"
    
    def parse_midi(self):
        for track_idx, track in enumerate(self.midi.tracks):
            current_time = 0
            active_notes = {}
            
            for msg in track:
                current_time += msg.time
                
                if msg.type == 'set_tempo':
                    self.tempo = msg.tempo
                
                if msg.type == 'note_on' and msg.velocity > 0:
                    active_notes[msg.note] = current_time
                
                elif (msg.type == 'note_off' or 
                      (msg.type == 'note_on' and msg.velocity == 0)):
                    if msg.note in active_notes:
                        start_time = active_notes.pop(msg.note)
                        duration = current_time - start_time
                        
                        self.notes_by_track[track_idx].append({
                            'note': msg.note,
                            'start': start_time,
                            'duration': duration,
                            'channel': msg.channel
                        })
        
        return self.notes_by_track
    
    def calculate_tempo_multiplier(self):
        if not self.notes_by_track:
            return 4
        
        min_duration = float('inf')
        for track_notes in self.notes_by_track.values():
            for note_data in track_notes:
                if note_data['duration'] > 0:
                    min_duration = min(min_duration, note_data['duration'])
        
        if min_duration == float('inf'):
            return 4
        
        units_per_beat = self.ticks_per_beat / min_duration
        
        # LIMITA a x16 per output più compatto!
        # Note molto corte verranno quantizzate, ma il TKL sarà gestibile
        possible_multipliers = [1, 2, 3, 4, 6, 8, 12, 16]
        
        for mult in possible_multipliers:
            if units_per_beat <= mult:
                return mult
        
        # MAX 16 invece di 64!
        return 16
    
    def ticks_to_tkl_units(self, ticks, multiplier):
        beats = ticks / self.ticks_per_beat
        units = beats * multiplier
        return max(1, round(units))
    
    def build_tkl_track(self, notes, multiplier):
        """Costruisce traccia TKL in formato COMPATTO con supporto ACCORDI
        
        NUOVO: Gestisce accordi (note simultanee)
        - Note allo stesso tempo → scritte insieme: A1B1C1---
        - Note in tempi diversi → separate: A1---B1---
        """
        if not notes:
            return ""
        
        sorted_notes = sorted(notes, key=lambda x: (x['start'], x['note']))
        
        # Raggruppa note per tempo di inizio CON TOLLERANZA
        # ARPEGGI: Note che iniziano entro 100 ticks sono considerate "vicine"
        # (gli arpeggi musicali hanno note sfalsate di pochi tick)
        TIME_TOLERANCE = 100  # Aumentato da 20 a 100!
        
        note_groups = []
        current_group = []
        group_last_time = None  # Tempo dell'ULTIMA nota del gruppo (non la prima!)
        
        for note_data in sorted_notes:
            note_start = note_data['start']
            
            if group_last_time is None:
                # Primo gruppo
                group_last_time = note_start
                current_group = [note_data]
            elif abs(note_start - group_last_time) <= TIME_TOLERANCE:
                # Nota vicina all'ULTIMA del gruppo corrente → CATENA!
                current_group.append(note_data)
                group_last_time = note_start  # Aggiorna con questa nota
            else:
                # Nota troppo lontana dall'ultima, crea nuovo gruppo
                note_groups.append({
                    'start': current_group[0]['start'],  # Usa start della prima nota
                    'notes': current_group
                })
                group_last_time = note_start
                current_group = [note_data]
        
        # Aggiungi ultimo gruppo
        if current_group:
            note_groups.append({
                'start': current_group[0]['start'],  # Usa start della prima nota del gruppo
                'notes': current_group
            })
        
        tkl_sequence = []
        last_time = 0
        
        for group in note_groups:
            start_time = group['start']
            notes_at_time = group['notes']
            
            # Aggiungi pause prima di queste note
            gap = start_time - last_time
            if gap > 0:
                pause_units = self.ticks_to_tkl_units(gap, multiplier)
                tkl_sequence.extend(['-'] * pause_units)
            
            # Se ci sono 2+ note vicine → controlla durate con logica intelligente
            if len(notes_at_time) >= 2:
                durations = [n['duration'] for n in notes_at_time]
                max_duration = max(durations)  # Calcola SEMPRE (serve dopo!)
                min_duration = min(durations)
                
                # LOGICA INTELLIGENTE per durate:
                # 1. Se le note iniziano MOLTO vicine (< 50 tick dalla prima alla ultima)
                #    → SEMPRE compatte (ignora durate)
                # 2. Altrimenti, usa tolleranza 50% (arpeggi hanno durate variate)
                
                time_span = notes_at_time[-1]['start'] - notes_at_time[0]['start']
                
                if time_span < 50:
                    # Note MOLTO vicine → sempre compatte!
                    same_duration = True
                else:
                    # Note più sparse → controlla durate con tolleranza 50%
                    tolerance = max(50, max_duration * 0.50)  # 50% o 50 ticks
                    same_duration = (max_duration - min_duration) <= tolerance
                
                if same_duration:
                    # ARPEGGIO COMPATTO: tutte le note insieme
                    chord_notes = [self.midi_note_to_name(n['note']) for n in notes_at_time]
                    tkl_sequence.append(''.join(chord_notes))
                    
                    # Durata: usa la più lunga
                    duration = max_duration
                    duration_units = self.ticks_to_tkl_units(duration, multiplier)
                    
                    if duration_units > 1:
                        tkl_sequence.extend(['-'] * (duration_units - 1))
                    
                    last_time = start_time + duration
                else:
                    # Durate diverse → scrivi separatamente
                    for note_data in notes_at_time:
                        note_name = self.midi_note_to_name(note_data['note'])
                        note_units = self.ticks_to_tkl_units(note_data['duration'], multiplier)
                        tkl_sequence.append(note_name)
                        
                        if note_units > 1:
                            tkl_sequence.extend(['-'] * (note_units - 1))
                        
                        last_time = start_time + note_data['duration']
            else:
                # Nota singola
                note_data = notes_at_time[0]
                note_name = self.midi_note_to_name(note_data['note'])
                note_units = self.ticks_to_tkl_units(note_data['duration'], multiplier)
                tkl_sequence.append(note_name)
                
                if note_units > 1:
                    tkl_sequence.extend(['-'] * (note_units - 1))
                
                last_time = start_time + note_data['duration']
        
        # FORMATO COMPATTO: C#3--------F2------ (no spazi)
        return ''.join(tkl_sequence)
    
    def build_tkl_multi_tracks(self, notes, multiplier, max_tracks=3):
        """Costruisce fino a 3 tracce separate per note simultanee
        
        FIXED: Sincronizzazione perfetta - tutte le tracce avanzano insieme
        
        Separa note simultanee su tracce diverse invece di scriverle compatte.
        NWN2 supporta fino a 3 TRACK per INSTRUMENT.
        
        Args:
            notes: Lista note da convertire
            multiplier: Moltiplicatore tempo
            max_tracks: Numero massimo tracce (default 3 per NWN2)
            
        Returns:
            Lista di stringhe TKL, una per traccia
        """
        if not notes:
            return [""]
        
        sorted_notes = sorted(notes, key=lambda x: (x['start'], x['note']))
        
        # Raggruppa note per tempo (stesso sistema di build_tkl_track)
        TIME_TOLERANCE = 100
        note_groups = []
        current_group = []
        group_last_time = None
        
        for note_data in sorted_notes:
            note_start = note_data['start']
            
            if group_last_time is None:
                group_last_time = note_start
                current_group = [note_data]
            elif abs(note_start - group_last_time) <= TIME_TOLERANCE:
                current_group.append(note_data)
                group_last_time = note_start
            else:
                note_groups.append({
                    'start': current_group[0]['start'],
                    'notes': current_group
                })
                group_last_time = note_start
                current_group = [note_data]
        
        if current_group:
            note_groups.append({
                'start': current_group[0]['start'],
                'notes': current_group
            })
        
        # Crea max_tracks tracce vuote
        tracks = [[] for _ in range(max_tracks)]
        last_time = 0
        
        for group in note_groups:
            start_time = group['start']
            notes_at_time = group['notes']
            
            # Calcola pause prima di queste note (COMUNE A TUTTE LE TRACCE)
            gap = start_time - last_time
            gap_units = self.ticks_to_tkl_units(gap, multiplier) if gap > 0 else 0
            
            # Ordina note per pitch (decrescente: più alta = TRACK_1)
            sorted_group = sorted(notes_at_time, key=lambda x: x['note'], reverse=True)
            
            # Prendi max max_tracks note (scarta le altre se più di 3)
            selected_notes = sorted_group[:max_tracks]
            
            # CRITICAL FIX: Usa la durata massima di TUTTO il gruppo originale
            # non solo delle note selezionate!
            max_duration = max(n['duration'] for n in notes_at_time)
            duration_units = self.ticks_to_tkl_units(max_duration, multiplier)
            
            # AGGIUNGI GAP A TUTTE LE TRACCE (prima di aggiungere le note)
            if gap_units > 0:
                for track_idx in range(max_tracks):
                    tracks[track_idx].extend(['-'] * gap_units)
            
            # AGGIUNGI NOTE/PAUSE A TUTTE LE TRACCE (con STESSA durata)
            for track_idx in range(max_tracks):
                # Se c'è una nota per questa traccia
                if track_idx < len(selected_notes):
                    note_data = selected_notes[track_idx]
                    note_name = self.midi_note_to_name(note_data['note'])
                    tracks[track_idx].append(note_name)
                    
                    # Aggiungi pause per durata (STESSA per tutte!)
                    if duration_units > 1:
                        tracks[track_idx].extend(['-'] * (duration_units - 1))
                else:
                    # Nessuna nota, solo pause per mantenere sincronizzazione
                    # CRITICAL: Usa STESSA duration_units di chi ha le note!
                    tracks[track_idx].extend(['-'] * duration_units)
            
            # Aggiorna last_time UNA SOLA VOLTA (fuori dal loop tracce)
            last_time = start_time + max_duration
        
        # Verifica sincronizzazione finale (tutte devono avere stessa lunghezza)
        track_lengths = [len(t) for t in tracks]
        if len(set(track_lengths)) > 1:
            # SAFETY: Se per qualche motivo non sono sincronizzate, allinea
            max_length = max(track_lengths)
            for track in tracks:
                while len(track) < max_length:
                    track.append('-')
        
        # Converti liste in stringhe e rimuovi tracce COMPLETAMENTE vuote
        tkl_tracks = []
        for track in tracks:
            if track and any(item != '-' for item in track):
                tkl_tracks.append(''.join(track))
            else:
                # Anche tracce vuote devono essere incluse per mantenere sync
                tkl_tracks.append(''.join(track) if track else '-' * len(tracks[0]))
        
        # Se nessuna traccia ha note, ritorna almeno una traccia vuota
        if not tkl_tracks or all(t == '' for t in tkl_tracks):
            tkl_tracks = ['']
        
        return tkl_tracks
    
    def separate_melody_accompaniment(self):
        """Separa intelligentemente melodia da accompagnamento
        
        CRITERI:
        - Melodia: note più alte, più movimento, meno accordi
        - Accompagnamento: note più basse, più accordi, pattern ripetitivi
        
        Returns:
            (melody_notes, accompaniment_notes)
        """
        all_notes = []
        for track_notes in self.notes_by_track.values():
            all_notes.extend(track_notes)
        
        if not all_notes:
            return [], []
        
        # Ordina per tempo
        all_notes.sort(key=lambda x: x['start'])
        
        # Raggruppa note simultanee (entro 50 tick)
        TIME_WINDOW = 50
        groups = []
        current_group = []
        current_time = None
        
        for note in all_notes:
            if current_time is None or note['start'] - current_time <= TIME_WINDOW:
                current_group.append(note)
                current_time = note['start'] if current_time is None else current_time
            else:
                if current_group:
                    groups.append(current_group)
                current_group = [note]
                current_time = note['start']
        
        if current_group:
            groups.append(current_group)
        
        # Analizza ogni gruppo
        melody_notes = []
        accompaniment_notes = []
        
        for group in groups:
            if len(group) == 1:
                # Nota singola → probabilmente melodia
                melody_notes.append(group[0])
            elif len(group) >= 3:
                # 3+ note → probabilmente accordo/accompagnamento
                accompaniment_notes.extend(group)
            else:
                # 2 note → guarda quale è più alta
                sorted_by_pitch = sorted(group, key=lambda x: x['note'], reverse=True)
                melody_notes.append(sorted_by_pitch[0])  # La più alta
                if len(sorted_by_pitch) > 1:
                    accompaniment_notes.extend(sorted_by_pitch[1:])  # Le altre
        
        return melody_notes, accompaniment_notes
    
    def calculate_true_length(self, tkl_track):
        """Calcola la lunghezza vera di una track considerando ripetizioni
        
        In NWN2: F2---F2---F2--- dura PIÙ di F2---------
        perché ogni nota consuma spazio extra!
        
        Returns:
            Numero di "unità temporali" effettive
        """
        length = 0
        i = 0
        while i < len(tkl_track):
            char = tkl_track[i]
            if char == '-':
                length += 1
                i += 1
            else:
                # È una nota (può essere C#3, F2, etc)
                note_str = char
                i += 1
                # Continua a leggere finché fa parte della nota
                while i < len(tkl_track) and tkl_track[i] not in ['-'] and (tkl_track[i].isdigit() or tkl_track[i] == '#'):
                    note_str += tkl_track[i]
                    i += 1
                
                # Una nota conta come 1 unità temporale
                length += 1
        
        return length
    
    def pad_tracks_to_match(self, track1, track2):
        """Padda entrambe le track alla stessa lunghezza "vera"
        
        Considera che note ripetute occupano più spazio!
        """
        len1 = self.calculate_true_length(track1)
        len2 = self.calculate_true_length(track2)
        
        if len1 < len2:
            # Padda track1
            diff = len2 - len1
            track1 += '-' * diff
        elif len2 < len1:
            # Padda track2
            diff = len1 - len2
            track2 += '-' * diff
        
        return track1, track2
    
    def organize_by_channel(self):
        channels = defaultdict(list)
        
        for track_notes in self.notes_by_track.values():
            for note_data in track_notes:
                channels[note_data['channel']].append(note_data)
        
        return channels
    
    def calculate_bpm(self):
        return round(60000000 / self.tempo)
    
    def write_nwn2_midi(self, output_file):
        """Genera MIDI con note trasposte per NWN2 (per preview/test)
        
        Questo MIDI permette di ascoltare come suonerà in NWN2
        senza dover testare in-game!
        """
        mid = mido.MidiFile(ticks_per_beat=self.ticks_per_beat)
        track = mido.MidiTrack()
        mid.tracks.append(track)
        
        # Imposta tempo
        track.append(mido.MetaMessage('set_tempo', tempo=self.tempo))
        
        # Raccogli tutte le note e le traspone per NWN2
        all_notes = []
        for track_notes in self.notes_by_track.values():
            for note_data in track_notes:
                # Trasponi la nota nel range NWN2
                original_note = note_data['note']
                if original_note < self.MIN_NOTE or original_note > self.MAX_NOTE:
                    transposed_note = self.transpose_to_range(original_note, highest_c=self.highest_c)
                else:
                    transposed_note = original_note
                
                all_notes.append({
                    'note': transposed_note,
                    'start': note_data['start'],
                    'duration': note_data['duration'],
                    'channel': note_data['channel']
                })
        
        # Ordina per tempo di inizio
        all_notes.sort(key=lambda x: x['start'])
        
        # Crea eventi MIDI
        current_time = 0
        for note_data in all_notes:
            # Calcola delta time
            delta = note_data['start'] - current_time
            
            # Note ON
            track.append(mido.Message(
                'note_on',
                note=note_data['note'],
                velocity=64,
                time=delta,
                channel=note_data['channel']
            ))
            
            # Note OFF
            track.append(mido.Message(
                'note_off',
                note=note_data['note'],
                velocity=0,
                time=note_data['duration'],
                channel=note_data['channel']
            ))
            
            current_time = note_data['start']
        
        mid.save(output_file)
    
    def convert_to_tkl(self, output_file, separate_melody=False, multi_track=False, language='en'):
        """Convert MIDI to TKL format with multilingual support
        
        Args:
            output_file: Path file TKL output
            separate_melody: Se True, separa melodia e accompagnamento
            multi_track: Se True, usa multi-track output (max 3 track per instrument)
            language: Language for TKL output comments ('en' or 'it')
            
        Returns:
            (tkl_file, midi_file, tempo, transposed_count)
        """
        self.parse_midi()
        
        if not self.notes_by_track:
            raise Exception("No notes found in MIDI file" if language == 'en' else "Nessuna nota trovata nel file MIDI")
        
        # Multi-track e separate_melody non sono compatibili
        if separate_melody and multi_track:
            multi_track = False  # Disabilita multi-track
        
        self.highest_c = self.find_highest_c_or_csharp()
        
        multiplier = self.calculate_tempo_multiplier()
        bpm = self.calculate_bpm()
        tkl_tempo = bpm * multiplier
        
        output = []
        output.append(f"# {t('tkl_header', language)}")
        output.append(f"# {t('tkl_tempo', language, tempo=tkl_tempo, bpm=bpm, mult=multiplier)}")
        
        if separate_melody:
            output.append(f"# {t('tkl_separation', language)}")
        
        if self.transposed_notes:
            output.append(f"#")
            output.append(f"# ✓ {t('tkl_transpose_auto', language, count=len(self.transposed_notes))}")
            output.append(f"#   {t('tkl_transpose_logic', language)}")
            output.append(f"#")
            for original, transposed in sorted(self.transposed_notes.items())[:10]:
                output.append(f"#   {original} → {transposed}")
            if len(self.transposed_notes) > 10:
                output.append(f"#   {t('tkl_and_other', language, count=len(self.transposed_notes) - 10)}")
            output.append(f"#")
            output.append(f"# {t('tkl_transpose_example', language)}")
        
        output.append("")
        
        if separate_melody:
            melody_notes, accompaniment_notes = self.separate_melody_accompaniment()
            
            if melody_notes and accompaniment_notes:
                output.append(f"INSTRUMENT_1  # {t('tkl_melody', language)}")
                output.append(f"# {t('tkl_notes_count', language, count=len(melody_notes))}")
                output.append("")
                
                melody_track = self.build_tkl_track(melody_notes, multiplier)
                output.append(f"TRACK_1:")
                
                accompaniment_track = self.build_tkl_track(accompaniment_notes, multiplier)
                melody_track, accompaniment_track = self.pad_tracks_to_match(melody_track, accompaniment_track)
                
                output.append(melody_track)
                output.append("")
                output.append("")
                
                output.append(f"INSTRUMENT_2  # {t('tkl_accompaniment', language)}")
                output.append(f"# {t('tkl_notes_count', language, count=len(accompaniment_notes))}")
                output.append("")
                output.append(f"TRACK_1:")
                output.append(accompaniment_track)
                output.append("")
            else:
                channels = self.organize_by_channel()
                for inst_idx, (channel, notes) in enumerate(sorted(channels.items()), start=1):
                    output.append(f"INSTRUMENT_{inst_idx}")
                    output.append(f"# {t('tkl_channel', language, channel=channel, count=len(notes))}")
                    output.append("")
                    
                    if multi_track:
                        tkl_tracks = self.build_tkl_multi_tracks(notes, multiplier)
                        for track_idx, track_content in enumerate(tkl_tracks, start=1):
                            output.append(f"TRACK_{track_idx}:")
                            output.append(track_content)
                            output.append("")
                    else:
                        tkl_track = self.build_tkl_track(notes, multiplier)
                        output.append(f"TRACK_1:")
                        output.append(tkl_track)
                        output.append("")
                    
                    output.append("")
        else:
            channels = self.organize_by_channel()
            
            for inst_idx, (channel, notes) in enumerate(sorted(channels.items()), start=1):
                output.append(f"INSTRUMENT_{inst_idx}")
                output.append(f"# {t('tkl_channel', language, channel=channel, count=len(notes))}")
                output.append("")
                
                if multi_track:
                    # Usa multi-track output
                    tkl_tracks = self.build_tkl_multi_tracks(notes, multiplier)
                    for track_idx, track_content in enumerate(tkl_tracks, start=1):
                        output.append(f"TRACK_{track_idx}:")
                        output.append(track_content)
                        output.append("")
                else:
                    # Usa single-track compact output
                    tkl_track = self.build_tkl_track(notes, multiplier)
                    output.append(f"TRACK_1:")
                    output.append(tkl_track)
                    output.append("")
                
                output.append("")
        
        output.append("")
        output.append(f"# === {t('tkl_instructions', language)} ===")
        output.append(f"# {t('tkl_instr_1', language, tempo=tkl_tempo)}")
        output.append(f"# {t('tkl_instr_2', language)}")
        output.append(f"# {t('tkl_instr_3', language)}")
        output.append(f"#")
        output.append(f"# {t('tkl_range', language)}")
        output.append(f"# {t('tkl_auto_transposed', language)}")
        output.append(f"#")
        output.append(f"# {t('tkl_format', language)}")
        output.append(f"# {t('tkl_format_benefit', language)}")
        
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write('\n'.join(output))
        
        midi_output_file = output_file.replace('.tkl.txt', '.nwn2.mid')
        self.write_nwn2_midi(midi_output_file)
        
        return output_file, midi_output_file, tkl_tempo, len(self.transposed_notes)
