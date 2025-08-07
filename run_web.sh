#!/bin/bash
# Run the comedy show web UI

echo "🚀 Starting AI Comedy Club Web UI..."
echo "✅ Model configured: Using Ollama llama3.2:3b"
echo ""
echo "🌐 Open your browser to: http://localhost:5555"
echo "🔊 Audio will play directly in your browser!"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

# Run the Flask app
.venv/bin/python web_app.py