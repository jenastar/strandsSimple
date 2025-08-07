#!/usr/bin/env python3
"""
Web UI for Comedy Show - Clean demonstration with browser audio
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
    """Run the comedy show and stream events to the web UI."""
    # Import and create agents here to avoid blocking Flask startup
    from agents import create_agents
    from tools import suggest_topic, get_performance_history
    import io
    from contextlib import redirect_stdout
    import re
    
    def call_agent_quietly(agent, message):
        """Call an agent and suppress tool output."""
        captured_output = io.StringIO()
        with redirect_stdout(captured_output):
            response = agent(message)
        return response
    
    def clean_agent_output(response):
        """Remove tool artifacts from agent output."""
        text = str(response)
        # Remove all "Tool #X: tool_name" patterns
        cleaned = re.sub(r'Tool #\d+: [^\n]*\n?', '', text)
        return cleaned.strip()
    
    # Create agents
    setup_bot, punchline_bot, compere = create_agents()
    
    # Introduction
    add_event('show_start', 'narrator', 'WELCOME TO THE AI COMEDY CLUB!')
    time.sleep(1)
    
    # Compere introduces the show
    intro = call_agent_quietly(compere, "Welcome the audience to the show!")
    intro_text = clean_agent_output(intro)
    add_event('speak', 'compere', intro_text)
    time.sleep(1)
    
    # Perform jokes
    for i in range(num_jokes):
        add_event('joke_start', 'narrator', f'--- Joke #{i+1} ---')
        
        # Get topic
        topic = suggest_topic()
        add_event('topic', 'narrator', f'Topic: {topic}')
        time.sleep(1)
        
        # Setup Bot
        add_event('thinking', 'setup_bot', 'Setup Bot thinking...')
        result = call_agent_quietly(setup_bot,
            f"Create a joke setup about {topic}. "
            f"Save it using the save_joke_setup tool."
        )
        setup_text = clean_agent_output(result)
        add_event('speak', 'setup_bot', setup_text)
        
        # Comedic pause
        add_event('pause', 'narrator', '...', delay=1500)
        time.sleep(1.5)
        
        # Punchline Bot
        add_event('thinking', 'punchline_bot', 'Punchline Bot thinking...')
        result = call_agent_quietly(punchline_bot,
            "Get the current setup and deliver a punchline! "
            "Then save the performance."
        )
        punchline_text = clean_agent_output(result)
        add_event('speak', 'punchline_bot', punchline_text)
        
        # Audience reaction
        add_event('audience', 'narrator', 'laugh')
        time.sleep(1)
    
    # Finale
    add_event('show_end', 'narrator', 'SHOW FINALE')
    finale = call_agent_quietly(compere, "Wrap up the show! Check performance history.")
    finale_text = clean_agent_output(finale)
    add_event('speak', 'compere', finale_text)
    add_event('audience', 'narrator', 'applause')
    
    # Show history
    history = get_performance_history()
    for i, joke in enumerate(history, 1):
        summary = f"Joke {i}: {joke['setup'][:50]}... → {joke['punchline'][:50]}..."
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
    print("\nPress Ctrl+C to stop the server\n")
    
    app.run(debug=False, host='0.0.0.0', port=5555)