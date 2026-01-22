"""
Main Window - EXACT replica of original layout with i18n
"""
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import os
import threading
from pathlib import Path

from .styles import COLORS
from .components import GlassCard, ModernButton, CleanLabel, AnimatedProgressBar
from .i18n import t, set_language, get_language

# Import converters
from ..core.nwn2_converter import NWN2TKLConverter
from ..core.online_converter import MidiToTKLConverter
from ..core.audio_converter import AudioToMidiConverter


class ConverterApp:
    """Main GUI - Exact replica of original stunning.py layout"""
    
    VERSION = "6.0.5-EXACT-LAYOUT"
    
    def __init__(self, root):
        self.root = root
        self.input_file = None
        self.output_dir = None
        
        self.setup_window()
        self.create_variables()
        self.create_ui()
    
    def setup_window(self):
        """Setup window"""
        self.root.title(t('window_title'))
        self.root.geometry("1000x800")  # Smaller initial size
        self.root.configure(bg=COLORS['bg_gradient_start'])
        self.root.resizable(True, True)  # MAKE IT RESIZABLE!
        
        # Center
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
    
    def create_variables(self):
        """Create variables"""
        self.output_format = tk.StringVar(value="nwn2")
        self.separate_melody = tk.BooleanVar(value=False)
        self.multi_track = tk.BooleanVar(value=False)
        self.language_var = tk.StringVar(value=get_language())
    
    def change_language(self, *args):
        """Change language"""
        lang = self.language_var.get()
        set_language(lang)
        
        # Rebuild UI
        for widget in self.root.winfo_children():
            widget.destroy()
        
        self.create_ui()
    
    def create_ui(self):
        """Create UI - EXACT original layout WITH SCROLLBAR"""
        # Main container with scrollbar
        main_container = tk.Frame(self.root, bg=COLORS['bg_gradient_start'])
        main_container.pack(fill='both', expand=True)
        
        # Create canvas and scrollbar
        canvas = tk.Canvas(main_container, bg=COLORS['bg_gradient_start'], 
                          highlightthickness=0)
        scrollbar = tk.Scrollbar(main_container, orient="vertical", command=canvas.yview)
        
        # Scrollable frame
        content = tk.Frame(canvas, bg=COLORS['bg_gradient_start'])
        
        # Configure scroll region
        content.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        # Create window in canvas
        canvas.create_window((0, 0), window=content, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Pack canvas and scrollbar
        canvas.pack(side="left", fill="both", expand=True, padx=20, pady=20)
        scrollbar.pack(side="right", fill="y")
        
        # Bind mousewheel
        def _on_mousewheel(event):
            canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        canvas.bind_all("<MouseWheel>", _on_mousewheel)
        
        # Header
        title = CleanLabel(content, text="🎵 MIDI to TKL Converter",
                          font_size=24, bold=True, fg=COLORS['primary'])
        title.pack(pady=(0, 10))
        
        # Language selector
        lang_frame = tk.Frame(content, bg=COLORS['bg_gradient_start'])
        lang_frame.pack(pady=5)
        
        tk.Label(lang_frame, text=f"{t('language')}: ",
                bg=COLORS['bg_gradient_start'],
                fg=COLORS['text_secondary'],
                font=('Segoe UI', 10)).pack(side='left')
        
        lang_combo = ttk.Combobox(lang_frame, textvariable=self.language_var,
                                 values=['en', 'it'], state='readonly', width=8)
        lang_combo.pack(side='left')
        lang_combo.bind('<<ComboboxSelected>>', self.change_language)
        
        tk.Frame(content, bg=COLORS['bg_gradient_start'], height=20).pack()
        
        # === FORMAT CARD ===
        format_card = GlassCard(content, width=900, height=200, bg=COLORS['bg_gradient_start'])
        format_card.pack(pady=15)
        
        format_title = CleanLabel(
            format_card,
            text=f"📋 {t('output_format')}",
            bg=COLORS['card_bg'],
            fg=COLORS['primary'],
            font_size=14
        )
        format_card.create_window(20, 20, anchor='nw', window=format_title)
        
        # Radio buttons with create_window
        style = ttk.Style()
        style.configure("Neon.TRadiobutton",
                       background=COLORS['card_bg'],
                       foreground=COLORS['text_primary'],
                       font=('Segoe UI', 11, 'bold'))
        
        nwn2_radio = ttk.Radiobutton(
            format_card,
            text=t('nwn2_title'),
            variable=self.output_format,
            value="nwn2",
            style="Neon.TRadiobutton"
        )
        format_card.create_window(40, 60, anchor='nw', window=nwn2_radio)
        
        nwn2_desc = tk.Label(
            format_card,
            text=t('nwn2_desc'),
            bg=COLORS['card_bg'],
            fg=COLORS['text_secondary'],
            font=('Segoe UI', 9),
            wraplength=800,
            justify='left'
        )
        format_card.create_window(65, 85, anchor='nw', window=nwn2_desc)
        
        online_radio = ttk.Radiobutton(
            format_card,
            text=t('online_title'),
            variable=self.output_format,
            value="online",
            style="Neon.TRadiobutton"
        )
        format_card.create_window(40, 125, anchor='nw', window=online_radio)
        
        online_desc = tk.Label(
            format_card,
            text=t('online_desc'),
            bg=COLORS['card_bg'],
            fg=COLORS['text_secondary'],
            font=('Segoe UI', 9),
            wraplength=800,
            justify='left'
        )
        format_card.create_window(65, 150, anchor='nw', window=online_desc)
        
        # === INPUT CARD === (EXACT POSITIONS)
        input_card = GlassCard(content, width=900, height=160,
                              bg=COLORS['bg_gradient_start'])
        input_card.pack(pady=15)
        
        input_title = CleanLabel(
            input_card,
            text=f"📂 {t('input_file')}",
            bg=COLORS['card_bg'],
            fg=COLORS['primary'],
            font_size=14
        )
        input_card.create_window(20, 20, anchor='nw', window=input_title)
        
        self.input_label = tk.Label(
            input_card,
            text=t('no_file'),
            bg=COLORS['card_bg'],
            fg=COLORS['text_secondary'],
            font=('Segoe UI', 11)
        )
        input_card.create_window(40, 70, anchor='nw', window=self.input_label)
        
        self.input_button = ModernButton(
            input_card,
            text=f"📁 {t('select_file')}",
            command=self.select_file,
            width=220,
            height=45,
            bg=COLORS['card_bg']
        )
        input_card.create_window(40, 100, anchor='nw', window=self.input_button)
        
        # === OUTPUT CARD === (EXACT POSITIONS)
        output_card = GlassCard(content, width=900, height=160,
                               bg=COLORS['bg_gradient_start'])
        output_card.pack(pady=15)
        
        output_title = CleanLabel(
            output_card,
            text=f"💾 {t('output_folder')}",
            bg=COLORS['card_bg'],
            fg=COLORS['primary'],
            font_size=14
        )
        output_card.create_window(20, 20, anchor='nw', window=output_title)
        
        self.output_label = tk.Label(
            output_card,
            text=t('same_folder'),
            bg=COLORS['card_bg'],
            fg=COLORS['text_secondary'],
            font=('Segoe UI', 11)
        )
        output_card.create_window(40, 70, anchor='nw', window=self.output_label)
        
        self.output_button = ModernButton(
            output_card,
            text=f"📂 {t('change_folder')}",
            command=self.select_output_dir,
            width=220,
            height=45,
            bg=COLORS['card_bg']
        )
        output_card.create_window(40, 100, anchor='nw', window=self.output_button)
        
        # Spacer
        tk.Frame(content, bg=COLORS['bg_gradient_start'], height=30).pack()
        
        # === OPTIONS CARD ===
        options_card = GlassCard(content, width=900, height=200,
                                bg=COLORS['bg_gradient_start'])
        options_card.pack(pady=15)
        
        options_title = CleanLabel(
            options_card,
            text=f"🎵 {t('advanced_options')}",
            bg=COLORS['card_bg'],
            fg=COLORS['primary'],
            font_size=14
        )
        options_card.create_window(20, 20, anchor='nw', window=options_title)
        
        style.configure("Neon.TCheckbutton",
                       background=COLORS['card_bg'],
                       foreground=COLORS['text_primary'],
                       font=('Segoe UI', 11, 'bold'))
        
        melody_check = ttk.Checkbutton(
            options_card,
            text=t('separate_melody'),
            variable=self.separate_melody,
            style="Neon.TCheckbutton"
        )
        options_card.create_window(40, 60, anchor='nw', window=melody_check)
        
        melody_desc = tk.Label(
            options_card,
            text=t('separate_melody_desc'),
            bg=COLORS['card_bg'],
            fg=COLORS['text_secondary'],
            font=('Segoe UI', 9),
            wraplength=800,
            justify='left'
        )
        options_card.create_window(65, 85, anchor='nw', window=melody_desc)
        
        # Multi-Track checkbox
        multitrack_check = ttk.Checkbutton(
            options_card,
            text=t('multi_track'),
            variable=self.multi_track,
            style="Neon.TCheckbutton"
        )
        options_card.create_window(40, 120, anchor='nw', window=multitrack_check)
        
        multitrack_desc = tk.Label(
            options_card,
            text=t('multi_track_desc'),
            bg=COLORS['card_bg'],
            fg=COLORS['text_secondary'],
            font=('Segoe UI', 9),
            wraplength=800,
            justify='left'
        )
        options_card.create_window(65, 145, anchor='nw', window=multitrack_desc)
        
        # === CONVERT BUTTON ===
        tk.Frame(content, bg=COLORS['bg_gradient_start'], height=20).pack()
        
        self.convert_button = ModernButton(
            content,
            text=t('convert_now'),
            command=self.start_conversion,
            width=400,
            height=70,
            bg=COLORS['bg_gradient_start']
        )
        self.convert_button.set_state('disabled')
        self.convert_button.pack(pady=20)
        
        # === PROGRESS BAR ===
        self.progress_bar = AnimatedProgressBar(
            content,
            width=400,
            height=30,
            bg=COLORS['bg_gradient_start']
        )
        self.progress_bar.pack(pady=10)
        
        # Status
        self.status_label = tk.Label(
            content,
            text="",
            bg=COLORS['bg_gradient_start'],
            fg=COLORS['text_secondary'],
            font=('Segoe UI', 10)
        )
        self.status_label.pack(pady=10)
    
    def select_file(self):
        """Select input file"""
        filetypes = [
            (t('midi_files'), "*.mid *.midi"),
            (t('audio_files'), "*.mp3 *.wav *.flac *.ogg"),
            ("All Files", "*.*")
        ]
        
        filename = filedialog.askopenfilename(
            title=t('select_file'),
            filetypes=filetypes
        )
        
        if filename:
            self.input_file = filename
            self.input_label.config(text=f"✓ {Path(filename).name}",
                                   fg=COLORS['success'])
            self.convert_button.set_state('normal')
    
    def select_output_dir(self):
        """Select output directory"""
        directory = filedialog.askdirectory(title=t('change_folder'))
        
        if directory:
            self.output_dir = directory
            self.output_label.config(text=directory, fg=COLORS['accent'])
    
    def update_status(self, message):
        """Update status"""
        self.status_label.config(text=message)
        self.root.update()
    
    def start_conversion(self):
        """Start conversion"""
        if not self.input_file:
            messagebox.showerror(t('conversion_error'), t('no_file_error'))
            return
        
        self.convert_button.set_state('disabled')
        self.progress_bar.start()  # Start animation
        self.update_status(t('converting'))
        
        thread = threading.Thread(target=self.convert_file, daemon=True)
        thread.start()
    
    def convert_file(self):
        """Convert file (runs in thread)"""
        try:
            output_dir = self.output_dir or str(Path(self.input_file).parent)
            
            # Get current language for TKL output
            current_language = get_language()
            
            # Check if audio
            ext = Path(self.input_file).suffix.lower()
            if ext in ['.mp3', '.wav', '.flac', '.ogg']:
                if not AudioToMidiConverter.is_available():
                    raise Exception("basic-pitch not installed!")
                
                self.update_status("🎵 Converting audio → MIDI...")
                midi_file = AudioToMidiConverter.convert(self.input_file, output_dir)
            else:
                midi_file = self.input_file
            
            format_type = self.output_format.get()
            base_name = Path(midi_file).stem
            
            if format_type == "nwn2":
                converter = NWN2TKLConverter(midi_file)
                tkl_file = os.path.join(output_dir, f"{base_name}_nwn2.tkl.txt")
                
                separate = self.separate_melody.get()
                multi_track = self.multi_track.get()
                
                # Pass language and multi_track to converter!
                tkl_file, midi_out, tempo, transposed = converter.convert_to_tkl(
                    tkl_file, separate, multi_track, language=current_language
                )
                
                info = f"✓ {t('tempo')}: {tempo}"
                if transposed > 0:
                    info += f"\n✓ {transposed} {t('transposed')}"
                if separate:
                    info += "\n✓ Melody + Accompaniment"
                if multi_track:
                    info += "\n✓ Multi-Track Output"
                info += f"\n✓ {t('midi_preview')}: {Path(midi_out).name}"
                
                self.show_success([tkl_file, midi_out], info)
            else:
                tkl_file, midi_out = MidiToTKLConverter.convert(midi_file, output_dir)
                info = f"✓ OnlineSequencer\n✓ {t('midi_preview')}: {Path(midi_out).name}"
                self.show_success([tkl_file, midi_out], info)
            
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror(
                t('conversion_error'), str(e)))
        finally:
            self.root.after(0, self.conversion_complete)
    
    def conversion_complete(self):
        """Cleanup"""
        self.progress_bar.stop()  # Stop animation
        self.convert_button.set_state('normal')
        self.update_status(t('success'))
    
    def show_success(self, files, info):
        """Show success"""
        def show():
            msg = f"{t('success')}\n\n{info}\n\nFiles:\n"
            for f in files:
                msg += f"• {Path(f).name}\n"
            
            messagebox.showinfo(t('success'), msg)
            
            # Open folder
            import subprocess
            import sys
            output_dir = str(Path(files[0]).parent)
            if os.name == 'nt':
                os.startfile(output_dir)
            elif sys.platform == 'darwin':
                subprocess.call(['open', output_dir])
            else:
                subprocess.call(['xdg-open', output_dir])
        
        self.root.after(0, show)
