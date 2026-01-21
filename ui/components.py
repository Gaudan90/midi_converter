"""
UI Components
Custom widgets: GlassCard, ModernButton, AnimatedProgressBar
"""
import tkinter as tk
from .styles import COLORS


class GlassCard(tk.Canvas):
    """Card con effetto glassmorphism"""
    def __init__(self, parent, **kwargs):
        self.card_width = kwargs.pop('width', 400)
        self.card_height = kwargs.pop('height', 150)
        bg_color = kwargs.pop('bg', COLORS['card_bg'])
        
        tk.Canvas.__init__(self, parent, width=self.card_width, height=self.card_height,
                          bg=bg_color, highlightthickness=0, **kwargs)
        
        self._draw_card()
    
    def _draw_card(self):
        """Disegna card con effetto vetro"""
        # Ombra
        self.create_rectangle(8, 8, self.card_width-2, self.card_height-2,
                            fill='#0A0A1A', outline='')
        
        # Sfondo card
        self.create_rectangle(0, 0, self.card_width-10, self.card_height-10,
                            fill=COLORS['card_bg'], outline='')
        
        # Bordo luminoso
        self.create_rectangle(0, 0, self.card_width-10, self.card_height-10,
                            outline=COLORS['card_border'], width=2)
        
        # Riflesso superiore
        self.create_rectangle(2, 2, self.card_width-12, 30,
                            fill='#2A2A4A', outline='')


class CleanLabel(tk.Label):
    """Label pulita con colori accesi"""
    def __init__(self, parent, text, **kwargs):
        font_size = kwargs.pop('font_size', 14)
        text_color = kwargs.pop('fg', COLORS['accent'])
        bg_color = kwargs.pop('bg', COLORS['card_bg'])
        bold = kwargs.pop('bold', True)
        
        font_weight = 'bold' if bold else 'normal'
        
        super().__init__(
            parent,
            text=text,
            fg=text_color,
            bg=bg_color,
            font=('Segoe UI', font_size, font_weight),
            **kwargs
        )


class AnimatedProgressBar(tk.Canvas):
    """Progress bar animata con effetti neon"""
    def __init__(self, parent, **kwargs):
        self.bar_width = kwargs.pop('width', 400)
        self.bar_height = kwargs.pop('height', 30)
        bg_color = kwargs.pop('bg', COLORS['card_bg'])
        
        tk.Canvas.__init__(self, parent, width=self.bar_width, height=self.bar_height,
                          bg=bg_color, highlightthickness=0, **kwargs)
        
        self.progress = 0
        self.is_running = False
        self._draw_bar()
    
    def _draw_bar(self):
        """Disegna progress bar"""
        self.delete("all")
        
        # Sfondo
        self.create_rectangle(5, 5, self.bar_width-5, self.bar_height-5,
                            fill='#0A0A1A', outline=COLORS['card_border'], width=2)
        
        if self.is_running:
            # Barra animata
            bar_width = int((self.bar_width - 20) * (self.progress / 100))
            
            # Gradiente della barra
            for i in range(0, bar_width, 2):
                color_pos = (i / bar_width) if bar_width > 0 else 0
                r = int(108 + (255 - 108) * color_pos)
                g = int(99 + (255 - 99) * color_pos)
                b = 255
                color = f'#{r:02x}{g:02x}{b:02x}'
                
                self.create_rectangle(10 + i, 10, 10 + i + 2, self.bar_height-10,
                                    fill=color, outline='')
            
            # Glow effect
            if bar_width > 0:
                self.create_rectangle(10, 10, 10 + bar_width, self.bar_height-10,
                                    outline=COLORS['accent'], width=1)
    
    def start(self):
        """Avvia animazione"""
        self.is_running = True
        self._animate()
    
    def stop(self):
        """Ferma animazione"""
        self.is_running = False
        self.progress = 0
        self._draw_bar()
    
    def set_progress(self, value):
        """Imposta progresso (0-100)"""
        self.progress = max(0, min(100, value))
        self._draw_bar()
    
    def _animate(self):
        """Animazione indeterminata"""
        if self.is_running:
            self.progress = (self.progress + 2) % 100
            self._draw_bar()
            self.after(30, self._animate)


class ModernButton(tk.Canvas):
    """Bottone moderno con gradienti e animazioni"""
    def __init__(self, parent, text, command, **kwargs):
        self.width = kwargs.pop('width', 200)
        self.height = kwargs.pop('height', 50)
        bg_color = kwargs.pop('bg', COLORS['card_bg'])
        
        tk.Canvas.__init__(self, parent, width=self.width, height=self.height, 
                          bg=bg_color, highlightthickness=0, **kwargs)
        
        self.text = text
        self.command = command
        self.is_hovered = False
        self.is_disabled = False
        
        self._draw_button()
        self.bind("<Button-1>", self._on_click)
        self.bind("<Enter>", self._on_enter)
        self.bind("<Leave>", self._on_leave)
        
    def _draw_button(self):
        """Disegna il bottone - FLAT STYLE con bordo neon"""
        self.delete("all")
        
        # Colori basati sullo stato
        if self.is_disabled:
            bg_color = '#3A3A5A'
            border_color = '#5A5A7A'
            text_color = '#8A8AAA'
        elif self.is_hovered:
            bg_color = '#7C73FF'  # Più chiaro al hover
            border_color = COLORS['accent']  # #00F5FF
            text_color = COLORS['text_primary']
        else:
            bg_color = COLORS['primary']  # #6C63FF
            border_color = COLORS['accent']  # #00F5FF
            text_color = COLORS['text_primary']
        
        # Sfondo piatto (NO gradiente!)
        self.create_rectangle(
            0, 0, self.width, self.height,
            fill=bg_color,
            outline=''
        )
        
        # Bordo neon spesso
        self.create_rectangle(
            0, 0, self.width, self.height,
            outline=border_color,
            width=3
        )
        
        # Testo centrato
        self.create_text(
            self.width // 2, self.height // 2,
            text=self.text,
            fill=text_color,
            font=('Segoe UI', 12, 'bold')
        )
    
    def _on_click(self, event):
        if not self.is_disabled and self.command:
            self.command()
    
    def _on_enter(self, event):
        if not self.is_disabled:
            self.is_hovered = True
            self._draw_button()
    
    def _on_leave(self, event):
        self.is_hovered = False
        self._draw_button()
    
    def set_state(self, state):
        """Imposta stato: 'normal' o 'disabled'"""
        self.is_disabled = (state == 'disabled')
        self._draw_button()
