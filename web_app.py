#!/usr/bin/env python3
"""
web_app.py - Flask web UI for the comedy show with real-time audio

Run this to get a web interface where you can watch and hear the comedy show.
Audio plays in your browser using Web Speech API.
"""

from flask import Flask, render_template, jsonify, Response
from flask_cors import CORS
import json
import time
import threading
import queue

app = Flask(__name__)
CORS(app)

# Queue for streaming events to the browser
event_queue = queue.Queue()

def add_event(event_type, character, text, delay=0):
    """Add an event to the queue for streaming to browser."""
    event = {
        'type': event_type,
        'character': character,
        'text': text,
        'delay': delay,
        'timestamp': time.time()
    }
    event_queue.put(json.dumps(event))

def perform_comedy_show_web(num_jokes=2):
    """
    Run the comedy show and stream events to the web UI.
    """
    # Import agents here to avoid blocking Flask startup
    from agents import setup_bot, punchline_bot, compere
    from tools import suggest_topic, get_performance_history
    
    # Introduction
    add_event('show_start', 'narrator', '🎭 WELCOME TO THE AI COMEDY CLUB! 🎭')
    time.sleep(1)
    
    # Compere introduces the show
    add_event('speak', 'narrator', 'Ladies and gentlemen...')
    print("🔍 DEBUG: Calling compere agent...", flush=True)
    try:
        result = compere("Welcome the audience to the show and introduce our comedy duo!")
        # Extract text from AgentResult
        if hasattr(result, 'message') and isinstance(result.message, dict):
            content = result.message.get('content', [])
            intro = content[0].get('text', '') if content else str(result)
        else:
            intro = result.message if hasattr(result, 'message') else str(result)
        print(f"🔍 DEBUG: Compere response: {intro[:200]}...", flush=True)
        add_event('speak', 'compere', intro)
    except Exception as e:
        print(f"❌ ERROR calling compere: {e}", flush=True)
        add_event('speak', 'compere', "Welcome everyone to our AI Comedy Show! Let's have some laughs!")
    time.sleep(1)  # Shorter pause
    
    # Perform jokes
    for i in range(num_jokes):
        add_event('joke_start', 'narrator', f'--- Joke #{i+1} ---')
        
        # Get topic
        topic = suggest_topic()
        add_event('topic', 'narrator', f'Topic: {topic}')
        time.sleep(1)
        
        # Setup Bot
        add_event('thinking', 'setup_bot', 'Setup Bot thinking...')
        print(f"🔍 DEBUG: Calling setup_bot with topic: {topic}", flush=True)
        try:
            result = setup_bot(
                f"Create a clever joke setup about {topic}. "
                f"Save it using the save_joke_setup tool."
            )
            # Extract text from AgentResult
            if hasattr(result, 'message') and isinstance(result.message, dict):
                content = result.message.get('content', [])
                setup_response = content[0].get('text', '') if content else str(result)
            else:
                setup_response = result.message if hasattr(result, 'message') else str(result)
            
            # Clean up common prefixes that shouldn't be in output
            prefixes_to_remove = [
                "Here's a possible punchline:",
                "Here's the setup:",
                "Here's the punchline:",
                "Here's the complete performance:",
                "I'll deliver the punchline:",
                "Save Joke Setup:",
            ]
            for prefix in prefixes_to_remove:
                if setup_response.startswith(prefix):
                    setup_response = setup_response[len(prefix):].strip()
            
            # Remove tool artifacts
            if '{"name"' in setup_response:
                # Extract just the joke text before any JSON
                setup_response = setup_response.split('{"name"')[0].strip()
            print(f"🔍 DEBUG: Setup response: {setup_response[:100]}...", flush=True)
            add_event('speak', 'setup_bot', setup_response)
        except Exception as e:
            print(f"❌ ERROR calling setup_bot: {e}", flush=True)
            # Don't use fallback - let the real error show
            add_event('speak', 'narrator', "Technical difficulties with the setup...")
            continue
        
        # Comedic pause (shorter)
        add_event('pause', 'narrator', '...', delay=1000)
        time.sleep(1)
        
        # Punchline Bot
        add_event('thinking', 'punchline_bot', 'Punchline Bot thinking...')
        print("🔍 DEBUG: Calling punchline_bot...", flush=True)
        try:
            result = punchline_bot(
                "Get the current setup and deliver a hilarious punchline! "
                "Then save the performance with your rating."
            )
            # Extract text from AgentResult
            if hasattr(result, 'message') and isinstance(result.message, dict):
                content = result.message.get('content', [])
                punchline_response = content[0].get('text', '') if content else str(result)
            else:
                punchline_response = result.message if hasattr(result, 'message') else str(result)
            
            # Clean up common prefixes and tool output
            prefixes_to_remove = [
                "Here's a possible punchline:",
                "Here's the punchline:",
                "Here's the complete performance:",
                "I'll deliver the punchline:",
            ]
            for prefix in prefixes_to_remove:
                if prefix in punchline_response:
                    punchline_response = punchline_response.split(prefix)[-1].strip()
            
            # Remove any tool call JSON artifacts
            if '```' in punchline_response:
                # Extract text before code blocks
                punchline_response = punchline_response.split('```')[0].strip()
            if '{"name"' in punchline_response:
                # Extract just the punchline before any JSON
                punchline_response = punchline_response.split('{"name"')[0].strip()
            if '"parameters"' in punchline_response:
                # Also check for parameters
                punchline_response = punchline_response.split('"parameters"')[0].strip()
            
            # Clean up any remaining artifacts
            punchline_response = punchline_response.replace('Tool #1:', '').replace('Tool #2:', '')
            punchline_response = punchline_response.replace('get_current_setup', '').strip()
            print(f"🔍 DEBUG: Punchline response: {punchline_response[:100]}...", flush=True)
            add_event('speak', 'punchline_bot', punchline_response)
        except Exception as e:
            print(f"❌ ERROR calling punchline_bot: {e}", flush=True)
            # Don't use fallback - let the real error show
            add_event('speak', 'narrator', "Technical difficulties with the punchline...")
        
        # Audience reaction
        if "excellent" in punchline_response.lower() or "great" in punchline_response.lower():
            add_event('audience', 'narrator', 'applause')
        elif "okay" in punchline_response.lower():
            add_event('audience', 'narrator', 'laugh')
        else:
            add_event('audience', 'narrator', 'groan')
        
        time.sleep(1)  # Shorter pause
    
    # Finale
    add_event('show_end', 'narrator', '🎊 SHOW FINALE 🎊')
    result = compere(
        "Wrap up the show! Check the performance history and audience mood, "
        "then give a fun closing statement."
    )
    # Extract text from AgentResult
    if hasattr(result, 'message') and isinstance(result.message, dict):
        content = result.message.get('content', [])
        finale = content[0].get('text', '') if content else str(result)
    else:
        finale = result.message if hasattr(result, 'message') else str(result)
    add_event('speak', 'compere', finale)
    add_event('audience', 'narrator', 'applause')
    
    # Show history
    history = get_performance_history()
    for i, joke in enumerate(history, 1):
        summary = f"Joke {i}: {joke['setup'][:50]}... → {joke['punchline'][:50]}... (Rating: {joke['rating']}⭐)"
        add_event('history', 'narrator', summary)
    
    add_event('complete', 'narrator', 'Show complete!')

@app.route('/')
def index():
    """Main page with the comedy show UI."""
    return render_template('index.html')

@app.route('/start_show')
def start_show():
    """Start the comedy show in a background thread."""
    # Clear the queue
    while not event_queue.empty():
        event_queue.get()
    
    print("🎬 Starting comedy show in background thread...", flush=True)
    
    # Start show in background
    thread = threading.Thread(target=perform_comedy_show_web, args=(2,))
    thread.daemon = True
    thread.start()
    
    return jsonify({'status': 'started'})

@app.route('/stream')
def stream():
    """Server-sent events stream for real-time updates."""
    def generate():
        while True:
            # Get event from queue (blocks until available)
            try:
                event = event_queue.get(timeout=1)
                yield f"data: {event}\n\n"
            except queue.Empty:
                # Send heartbeat to keep connection alive
                yield f"data: {json.dumps({'type': 'heartbeat'})}\n\n"
    
    return Response(generate(), mimetype="text/event-stream")

if __name__ == '__main__':
    print("🚀 Starting Comedy Show Web UI...")
    print("🌐 Open your browser to: http://localhost:5555")
    print("🔊 Audio will play in your browser using Web Speech API")
    print("📝 Agents will be loaded when you start a show")
    print("\nPress Ctrl+C to stop the server\n")
    
    # Run with debug=False to avoid reloader issues with Strands
    app.run(debug=False, host='0.0.0.0', port=5555)