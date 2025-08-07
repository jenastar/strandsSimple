#!/usr/bin/env python3
"""
audio_file_generator.py - Generate audio files for the comedy show

This creates audio files you can actually listen to after the show runs.
More practical for CLI/remote usage than real-time TTS.
"""

import os
import pyttsx3
from datetime import datetime

class AudioFileGenerator:
    """Generate audio files for later playback."""
    
    def __init__(self, output_dir="comedy_show_audio"):
        """Initialize the audio file generator."""
        self.output_dir = output_dir
        self.audio_files = []
        self.transcript = []
        
        # Create output directory
        os.makedirs(output_dir, exist_ok=True)
        
        # Initialize TTS engine
        try:
            self.engine = pyttsx3.init()
            self.available = True
            print(f"📁 Audio files will be saved to: {output_dir}/")
        except Exception as e:
            print(f"⚠️ TTS not available: {e}")
            self.available = False
    
    def add_speech(self, text, character='narrator', sequence_num=0):
        """Add speech to the show and save as audio file."""
        if not self.available:
            return None
            
        # Generate filename
        timestamp = datetime.now().strftime("%H%M%S")
        filename = f"{sequence_num:03d}_{character}_{timestamp}.mp3"
        filepath = os.path.join(self.output_dir, filename)
        
        # Save to file
        self.engine.save_to_file(text, filepath)
        self.engine.runAndWait()
        
        # Track for later
        self.audio_files.append(filepath)
        self.transcript.append({
            'character': character,
            'text': text,
            'file': filename
        })
        
        return filename
    
    def save_transcript(self):
        """Save a transcript with audio file references."""
        transcript_path = os.path.join(self.output_dir, "transcript.txt")
        
        with open(transcript_path, 'w') as f:
            f.write("COMEDY SHOW TRANSCRIPT\n")
            f.write("=" * 50 + "\n\n")
            
            for entry in self.transcript:
                f.write(f"[{entry['character'].upper()}] - {entry['file']}\n")
                f.write(f"{entry['text']}\n")
                f.write("-" * 30 + "\n\n")
        
        print(f"📝 Transcript saved: {transcript_path}")
    
    def create_playlist(self):
        """Create an M3U playlist for easy playback."""
        playlist_path = os.path.join(self.output_dir, "comedy_show.m3u")
        
        with open(playlist_path, 'w') as f:
            f.write("#EXTM3U\n")
            f.write("#PLAYLIST:AI Comedy Show\n\n")
            
            for filepath in self.audio_files:
                filename = os.path.basename(filepath)
                f.write(f"#EXTINF:-1,{filename}\n")
                f.write(f"{filename}\n")
        
        print(f"🎵 Playlist created: {playlist_path}")
        print(f"   Open with VLC, Windows Media Player, etc.")
    
    def finish(self):
        """Finalize audio generation."""
        if not self.available:
            return
            
        self.save_transcript()
        self.create_playlist()
        
        print(f"\n✅ Audio generation complete!")
        print(f"   {len(self.audio_files)} audio files created")
        print(f"   Directory: {os.path.abspath(self.output_dir)}")
        print(f"\n📻 To listen:")
        print(f"   1. Navigate to {self.output_dir}/")
        print(f"   2. Open comedy_show.m3u in your media player")
        print(f"   3. Or play files in order (001_*, 002_*, etc.)")