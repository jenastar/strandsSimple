# Audio Comedy Show

This branch adds text-to-speech capabilities to the comedy show demo!

## Features

- Different voices for each character (Setup Bot, Punchline Bot, Compere)
- Audience reactions (laughs, applause, groans)
- Comedic timing with pauses
- Graceful fallback when TTS isn't available

## Installation

### Install TTS Dependencies

The Python package `pyttsx3` is already installed in the venv, but it requires a system-level TTS engine:

#### Linux/WSL:
```bash
# REQUIRED: Install system TTS engine
sudo apt-get install espeak espeak-ng

# Python package already installed via:
# uv pip install --python .venv/bin/python pyttsx3
```

#### macOS:
```bash
# macOS has 'say' command built-in
pip install pyttsx3
```

#### Windows:
```bash
# Windows has SAPI5 built-in
pip install pyttsx3
```

## Usage

```bash
# Run with audio (default)
.venv/bin/python main.py

# Run without audio
.venv/bin/python main.py --no-audio
```

## Important: Audio Playback in CLI

**The Reality Check:** When running in a terminal (especially WSL/SSH), audio plays on the HOST machine, not your local computer!

### Where You'll Actually Hear Audio:
- ✅ **Local terminal on your machine**: Audio plays through your speakers
- 🤔 **WSL**: Requires PulseAudio/WSLg setup (complex)
- ❌ **SSH session**: Audio plays on remote server (you won't hear it)
- ❌ **Docker container**: No audio without special configuration

### Practical Solutions:

1. **Generate Audio Files** (Recommended for remote/CLI):
   ```bash
   # Run the show and generate audio files
   .venv/bin/python audio_file_generator.py
   
   # Then download and play locally
   # Files saved to comedy_show_audio/
   ```

2. **Run Locally**: 
   - Clone the repo to your local machine
   - Run directly in local terminal (not SSH/WSL)

3. **Web Interface**: 
   - Could add a web UI that streams audio to browser
   - More complex but works anywhere

## How It Works

1. **audio.py**: Handles all TTS functionality
   - Initializes pyttsx3 engine
   - Maps different voices to characters
   - Adjusts speech rate for personality
   - Provides audience reactions

2. **main.py**: Integrates audio into the show
   - Speaks each agent's response
   - Adds comedic pauses
   - Plays audience reactions based on performance

3. **Graceful Fallback**: If TTS isn't available:
   - Shows warning message
   - Continues show in text-only mode
   - No crashes or errors

## Character Voices

- **Setup Bot**: First available voice (often male), slower pace
- **Punchline Bot**: Second voice (often female), energetic pace  
- **Compere**: Third voice or default, normal pace
- **Narrator**: Default voice, faster pace

## Troubleshooting

If audio doesn't work:

1. Check espeak is installed: `which espeak`
2. Test pyttsx3: `python3 -c "import pyttsx3; engine = pyttsx3.init(); engine.say('test'); engine.runAndWait()"`
3. Run with `--no-audio` flag to bypass audio

## Architecture Benefits

This demonstrates:
- **Modular design**: Audio is a separate module, easily pluggable
- **Graceful degradation**: Works with or without audio
- **Configuration flexibility**: Easy to adjust voices, rates, reactions
- **Clean integration**: Minimal changes to existing code