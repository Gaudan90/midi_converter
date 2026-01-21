"""
Audio to MIDI Converter
Uses basic-pitch library to convert audio to MIDI
"""
import os
from pathlib import Path


class AudioToMidiConverter:
    """
    Audio to MIDI converter using basic-pitch
    
    Note: Requires basic-pitch library
    Install with: pip install basic-pitch
    """
    
    VERSION = "6.0.2-CLEAN-ARCH"
    
    @staticmethod
    def is_available():
        """
        Check if basic-pitch is available
        
        Returns:
            True if available, False otherwise
        """
        try:
            import basic_pitch
            return True
        except ImportError:
            return False
    
    @staticmethod
    def convert(audio_file, output_dir):
        """
        Convert audio file to MIDI
        
        Args:
            audio_file: Path to audio file
            output_dir: Output directory
            
        Returns:
            Path to generated MIDI file
            
        Raises:
            Exception if conversion fails
        """
        try:
            from basic_pitch.inference import predict_and_save
            from basic_pitch import ICASSP_2022_MODEL_PATH
            
            base_name = Path(audio_file).stem
            
            predict_and_save(
                [audio_file],
                output_dir,
                True,  # Save MIDI
                False,  # Don't save model outputs
                False,  # Don't save notes
                False,  # Don't save note events
                model_or_model_path=ICASSP_2022_MODEL_PATH
            )
            
            midi_file = os.path.join(output_dir, f"{base_name}_basic_pitch.mid")
            return midi_file
            
        except Exception as e:
            raise Exception(f"Audio to MIDI conversion error: {str(e)}")
