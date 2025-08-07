#!/usr/bin/env python3
"""
web_app_simple.py - Simplified Flask web UI using Ollama directly

This version bypasses Strands agents and calls Ollama directly for faster response.
"""

from flask import Flask, render_template, jsonify, Response
from flask_cors import CORS
import json
import time
import threading
import queue
import ollama
import random
from tools import joke_storage, audience_reactions, performance_tracking

app = Flask(__name__)
CORS(app)

# Queue for streaming events
event_queue = queue.Queue()

# Ollama client
client = ollama.Client(host='http://localhost:32768')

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

def get_llm_response(prompt, role="comedian"):
    """Get response from Ollama directly."""
    try:
        response = client.chat(
            model='llama3.2:3b',
            messages=[
                {'role': 'system', 'content': f'You are a {role}. Be brief and funny.'},
                {'role': 'user', 'content': prompt}
            ],
            stream=False
        )
        return response['message']['content']
    except Exception as e:
        print(f"ERROR calling Ollama: {e}")
        return f"*improvises due to technical difficulties* ... Well, this is awkward!"

def perform_comedy_show_simple(num_jokes=2):
    """
    Run a simplified comedy show using direct Ollama calls.
    """
    
    # Introduction
    add_event('show_start', 'narrator', '🎭 WELCOME TO THE AI COMEDY CLUB! 🎭')
    time.sleep(1)
    
    # Compere introduces
    add_event('speak', 'narrator', 'Ladies and gentlemen...')
    intro = get_llm_response(
        "You're a comedy show host. Welcome the audience and introduce a comedy duo act in 2-3 sentences.",
        role="comedy show host"
    )
    add_event('speak', 'compere', intro)
    time.sleep(2)
    
    # Perform jokes
    topics = ["technology", "food", "travel", "pets", "shopping", "exercise"]
    
    for i in range(num_jokes):
        add_event('joke_start', 'narrator', f'--- Joke #{i+1} ---')
        
        # Pick a topic
        topic = random.choice(topics)
        add_event('topic', 'narrator', f'Topic: {topic}')
        time.sleep(1)
        
        # Setup Bot creates setup
        add_event('thinking', 'setup_bot', 'Setup Bot thinking...')
        setup_prompt = f"Create a clever joke setup about {topic}. Just the setup, no punchline. Keep it to 1-2 sentences max."
        setup = get_llm_response(setup_prompt, role="joke setup comedian")
        
        # Save the setup
        joke_storage['current_setup'] = setup
        add_event('speak', 'setup_bot', setup)
        
        # Comedic pause
        add_event('pause', 'narrator', '...', delay=2000)
        time.sleep(2)
        
        # Punchline Bot delivers punchline
        add_event('thinking', 'punchline_bot', 'Punchline Bot thinking...')
        punchline_prompt = f"The joke setup is: '{setup}'. Deliver a hilarious punchline for this setup. Be creative and funny!"
        punchline = get_llm_response(punchline_prompt, role="punchline comedian")
        
        add_event('speak', 'punchline_bot', punchline)
        
        # Rate the joke
        rating = random.choice([3, 4, 4, 5])  # Mostly good ratings
        performance_tracking.append({
            'setup': setup,
            'punchline': punchline,
            'rating': rating
        })
        
        # Audience reaction based on rating
        if rating >= 4:
            add_event('audience', 'narrator', 'applause')
            reaction_text = "The crowd loves it!"
        elif rating == 3:
            add_event('audience', 'narrator', 'laugh')
            reaction_text = "Pretty good!"
        else:
            add_event('audience', 'narrator', 'groan')
            reaction_text = "Tough crowd..."
        
        add_event('speak', 'narrator', reaction_text)
        time.sleep(2)
    
    # Finale
    add_event('show_end', 'narrator', '🎊 SHOW FINALE 🎊')
    finale = get_llm_response(
        f"You're a comedy show host. The show just ended with {num_jokes} jokes performed. Give a fun closing statement in 2-3 sentences.",
        role="comedy show host"
    )
    add_event('speak', 'compere', finale)
    add_event('audience', 'narrator', 'applause')
    
    # Show history
    for i, joke in enumerate(performance_tracking, 1):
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
    
    # Clear performance history
    performance_tracking.clear()
    
    # Start show in background
    thread = threading.Thread(target=perform_comedy_show_simple, args=(2,))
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
                yield f"data: {json.dumps({'type': 'heartbeat'})}\n\n"
    
    return Response(generate(), mimetype="text/event-stream")

if __name__ == '__main__':
    print("🚀 Starting Comedy Show Web UI (Simplified Version)...")
    print("✅ Using Ollama llama3.2:3b directly (no Strands agents)")
    print("\n🌐 Open your browser to: http://localhost:5555")
    print("🔊 Audio will play in your browser using Web Speech API")
    print("\nPress Ctrl+C to stop the server\n")
    
    app.run(debug=True, host='0.0.0.0', port=5555)