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
