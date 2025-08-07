#!/usr/bin/env python3
"""
audio.py - Text-to-Speech module for the comedy show

Provides different voices for each character and handles audio playback.
Uses pyttsx3 for offline TTS capability.
"""

import pyttsx3
import threading
import time

class ComedyAudioPlayer:
    """Manages text-to-speech with different voices for each character."""
    
    def __init__(self):
        """Initialize the TTS engine and configure voices."""
        try:
            self.engine = pyttsx3.init()
            
            # Get available voices
            self.voices = self.engine.getProperty('voices')
        except Exception as e:
            print(f"⚠️ Audio initialization failed: {e}")
            print("   Audio will be disabled. Install espeak for Linux/WSL:")
            print("   sudo apt-get install espeak espeak-ng")
            self.engine = None
            self.voices = []
        
        # Configure speech settings if engine initialized
        if self.engine:
            self.engine.setProperty('rate', 150)  # Speech speed (words per minute)
            self.engine.setProperty('volume', 0.9)  # Volume level (0.0 to 1.0)
        
        # Map characters to voice indices (will vary by system)
        self._setup_character_voices()
        
        # Thread lock for sequential speech
        self.speech_lock = threading.Lock()
        
    def _setup_character_voices(self):
        """
        Map characters to different voices.
        Tries to assign distinct voices, falls back gracefully if limited voices available.
        """
        num_voices = len(self.voices)
        
        if num_voices == 0:
            print("⚠️ No TTS voices found! Audio will be disabled.")
            self.voices_available = False
            return
            
        self.voices_available = True
        
        # Try to assign different voices to each character
        # These indices will be modulo'd by available voices
        self.character_voices = {
            'setup_bot': 0,      # Try for first voice (often male)
            'punchline_bot': 1 if num_voices > 1 else 0,  # Try for second voice (often female)
            'compere': 2 if num_voices > 2 else 0,  # Try for third voice
            'narrator': 0,  # Use default voice for narrator
        }
        
        # Adjust speech rates for character personality
        self.character_rates = {
            'setup_bot': 140,      # Slightly slower for setup delivery
            'punchline_bot': 160,  # Faster for energetic punchlines
            'compere': 150,        # Normal pace for MC
            'narrator': 170,       # Faster for stage directions
        }
        
        # Print available voices for debugging
        print(f"\n🔊 Audio System Initialized")
        print(f"   Found {num_voices} voice(s):")
        for i, voice in enumerate(self.voices[:3]):  # Show first 3 voices
            print(f"   {i}: {voice.name}")
        
    def speak(self, text, character='narrator', wait=True):
        """
        Speak the given text using the appropriate character voice.
        
        Args:
            text: The text to speak
            character: Which character is speaking ('setup_bot', 'punchline_bot', 'compere', 'narrator')
            wait: If True, wait for speech to complete before returning
        """
        if not self.voices_available or not self.engine:
            return
            
        with self.speech_lock:
            # Get voice index for character
            voice_idx = self.character_voices.get(character, 0)
            voice_idx = voice_idx % len(self.voices)  # Ensure valid index
            
            # Set voice and rate for this character
            self.engine.setProperty('voice', self.voices[voice_idx].id)
            self.engine.setProperty('rate', self.character_rates.get(character, 150))
            
            # Speak the text
            self.engine.say(text)
            
            if wait:
                self.engine.runAndWait()
            else:
                # For non-blocking speech (not used in this demo)
                self.engine.startLoop(False)
                self.engine.iterate()
                self.engine.endLoop()
    
    def add_comedic_pause(self, duration=1.5):
        """Add a dramatic pause for comedic timing."""
        time.sleep(duration)
    
    def play_audience_reaction(self, reaction_type='laugh'):
        """
        Simulate audience reactions with speech.
        Could be extended with actual sound effects later.
        """
        if not self.engine or not self.voices_available:
            return
            
        reactions = {
            'laugh': "Ha ha ha ha ha!",
            'groan': "Ohhhhh...",
            'applause': "Clap clap clap clap!",
            'crickets': "... ... ...",
            'gasp': "Gasp!",
        }
        
        if reaction_type in reactions:
            # Use a different voice/rate for audience
            with self.speech_lock:
                self.engine.setProperty('rate', 200)  # Fast for crowd effect
                self.engine.setProperty('volume', 0.7)  # Slightly quieter
                self.engine.say(reactions[reaction_type])
                self.engine.runAndWait()
                self.engine.setProperty('volume', 0.9)  # Reset volume

# Global audio player instance
audio_player = None

def init_audio():
    """Initialize the global audio player."""
    global audio_player
    audio_player = ComedyAudioPlayer()
    return audio_player

def get_audio_player():
    """Get the global audio player instance."""
    global audio_player
    if audio_player is None:
        audio_player = init_audio()
    return audio_player