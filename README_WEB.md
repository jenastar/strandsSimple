# AI Comedy Club - Web UI 🎭

A Flask web application that streams the AI comedy show in real-time with browser-based text-to-speech!

## Features

✨ **Real-time streaming** - Watch the comedy unfold live
🔊 **Browser-based TTS** - Audio plays directly in your browser
🎨 **Beautiful UI** - Colorful, animated interface
🎭 **Character voices** - Different voices for each comedian
👏 **Audience reactions** - Dynamic applause, laughs, and groans
📊 **Performance stats** - See joke ratings at the end

## Quick Start

```bash
# Run the web server
./run_web.sh

# Or manually:
.venv/bin/python web_app.py
```

Then open your browser to: **http://localhost:5555**

## How It Works

### Architecture

```
Browser (Client)                    Flask Server (Backend)
┌─────────────────┐                ┌──────────────────────┐
│                 │                │                      │
│  Web Interface  │◄──SSE Stream───│  Comedy Show Engine  │
│  + Web Speech   │                │  (Agents + Ollama)   │
│     API         │                │                      │
└─────────────────┘                └──────────────────────┘
        ↓                                     ↓
   Audio plays in                    LLM generates comedy
   your browser!                     in real-time
```

### Components

1. **web_app.py** - Flask server
   - Runs the comedy show in background thread
   - Streams events via Server-Sent Events (SSE)
   - Sends text + metadata to browser

2. **templates/index.html** - Web interface
   - Clean, modern UI
   - Real-time transcript display
   - Audio controls

3. **static/js/comedy-show.js** - Client-side logic
   - Receives SSE stream
   - Uses Web Speech API for TTS
   - Manages character voices
   - Plays audience reactions

4. **static/css/style.css** - Styling
   - Gradient backgrounds
   - Character-specific colors
   - Smooth animations

## Browser Audio Features

### Text-to-Speech
- Uses browser's built-in Web Speech API
- No server-side audio generation needed
- Works on all modern browsers

### Character Voices
The app automatically assigns different voices:
- **Setup Bot** - First available voice, slower pace
- **Punchline Bot** - Second voice, energetic pace
- **Compere** - Third voice, normal pace
- **Narrator** - Default voice

### Voice Selection
- Auto-detect available voices
- Manual voice selection dropdown
- Remembers your preference

## Advantages Over CLI Audio

| Feature | CLI Audio | Web UI Audio |
|---------|-----------|--------------|
| **Where it plays** | Server/WSL | Your browser |
| **Remote access** | ❌ Can't hear | ✅ Works anywhere |
| **Installation** | Needs espeak | Nothing needed |
| **Voice options** | Limited | Many browser voices |
| **Visual feedback** | Text only | Rich UI + animations |

## Troubleshooting

### No audio?
1. Check browser supports Web Speech API (all modern browsers do)
2. Make sure browser audio isn't muted
3. Try selecting a different voice from dropdown

### Show not starting?
1. Ensure Ollama is running: `docker ps | grep ollama`
2. Check port 32768 is accessible
3. Verify llama3.2:3b model is installed

### Connection issues?
- Check Flask is running on port 5555
- Try http://127.0.0.1:5555 instead of localhost
- Check firewall isn't blocking port 5555

## Development

### Adding New Features

To add new event types:

1. Add event in `web_app.py`:
```python
add_event('custom_event', 'character', 'text')
```

2. Handle in `comedy-show.js`:
```javascript
case 'custom_event':
    this.handleCustomEvent(event);
    break;
```

### Customizing Voices

Edit character voice assignments in `comedy-show.js`:
```javascript
assignCharacterVoices() {
    // Your custom voice logic
}
```

## Why This Approach?

1. **Accessibility** - Works from any device with a browser
2. **No installation** - Browser handles all audio
3. **Real-time** - See and hear the show as it happens
4. **Cross-platform** - Works on Windows, Mac, Linux, mobile
5. **Remote-friendly** - Perfect for WSL, SSH, containers

## Tech Stack

- **Backend**: Flask + Server-Sent Events
- **Frontend**: Vanilla JavaScript + Web Speech API
- **Styling**: Modern CSS with animations
- **AI**: Strands + Ollama (llama3.2:3b)

## Next Steps

Potential enhancements:
- Add sound effects (drum rolls, rimshots)
- Record and download shows
- Multiple show formats
- Audience participation
- WebSocket for bidirectional communication