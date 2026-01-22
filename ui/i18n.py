"""
Internationalization (i18n) System
Supports: English (default), Italian
"""

# Current language
_current_language = 'en'

# Translations
TRANSLATIONS = {
    'en': {
        'window_title': 'MIDI to TKL Converter',
        'output_format': 'OUTPUT FORMAT',
        'input_file': 'INPUT FILE',
        'output_folder': 'OUTPUT FOLDER',
        'advanced_options': 'ADVANCED OPTIONS',
        'nwn2_title': '🎮 NWN2 TKL Performer (Neverwinter Nights 2)',
        'nwn2_desc': 'Range C1-C#3 | Auto-Transpose | Automatic TEMPO',
        'online_title': '🌐 OnlineSequencer TKL (Original)',
        'online_desc': 'Compatible with OnlineSequencer and similar systems',
        'separate_melody': 'Automatically separate Melody + Accompaniment',
        'separate_melody_desc': 'Detects main melody and accompaniment (NWN2 only)',
        'multi_track': 'Use Multi-Track Output (up to 3 tracks per instrument)',
        'multi_track_desc': 'Splits simultaneous notes into separate tracks (clearer, easier to edit)',
        'select_file': 'SELECT FILE',
        'change_folder': 'CHANGE FOLDER',
        'convert_now': '🔄 CONVERT NOW',
        'no_file': 'No file selected',
        'same_folder': 'Same folder as input file',
        'converting': '🔄 Converting...',
        'success': '✓ Conversion completed!',
        'tempo': 'TEMPO',
        'transposed': 'transposed',
        'midi_preview': 'MIDI preview',
        'language': 'Language',
        'no_file_error': 'Please select a file!',
        'conversion_error': 'Conversion error',
        'midi_files': 'MIDI Files',
        'audio_files': 'Audio Files',
        # TKL Output translations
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
        'window_title': 'Convertitore MIDI to TKL',
        'output_format': 'FORMATO DI OUTPUT',
        'input_file': 'FILE DI INPUT',
        'output_folder': 'CARTELLA DI DESTINAZIONE',
        'advanced_options': 'OPZIONI AVANZATE',
        'nwn2_title': '🎮 NWN2 TKL Performer (Neverwinter Nights 2)',
        'nwn2_desc': 'Range C1-C#3 | Auto-Trasposizione | TEMPO automatico',
        'online_title': '🌐 OnlineSequencer TKL (Original)',
        'online_desc': 'Compatibile con OnlineSequencer e sistemi simili',
        'separate_melody': 'Separa automaticamente Melodia + Accompagnamento',
        'separate_melody_desc': 'Rileva melodia e accompagnamento (solo NWN2)',
        'multi_track': 'Usa Output Multi-Traccia (fino a 3 tracce per strumento)',
        'multi_track_desc': 'Separa note simultanee su tracce diverse (più chiaro, facile da editare)',
        'select_file': 'SELEZIONA FILE',
        'change_folder': 'CAMBIA CARTELLA',
        'convert_now': '🔄 CONVERTI ORA',
        'no_file': 'Nessun file selezionato',
        'same_folder': 'Stessa cartella del file di input',
        'converting': '🔄 Conversione...',
        'success': '✓ Conversione completata!',
        'tempo': 'TEMPO',
        'transposed': 'trasposte',
        'midi_preview': 'MIDI preview',
        'language': 'Lingua',
        'no_file_error': 'Seleziona un file!',
        'conversion_error': 'Errore conversione',
        'midi_files': 'File MIDI',
        'audio_files': 'File Audio',
        # TKL Output translations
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


def set_language(lang):
    """Set language (en or it)"""
    global _current_language
    if lang in TRANSLATIONS:
        _current_language = lang


def get_language():
    """Get current language"""
    return _current_language


def t(key):
    """Translate key"""
    return TRANSLATIONS.get(_current_language, TRANSLATIONS['en']).get(key, key)
