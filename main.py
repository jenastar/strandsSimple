#!/usr/bin/env python3
"""
Comedy Show Demo - Clean demonstration of orchestrating Strands agents

Shows how agents collaborate using tools to share information.
"""

from agents import create_agents
from tools import suggest_topic, get_performance_history
import time
import re
import sys
import io
from contextlib import redirect_stdout

def clean_agent_output(response):
    """Remove tool artifacts from agent output."""
    text = str(response)
    
    # The structure is: "Tool #X: tool_nameActual Response" (sometimes without newline)
    # We need to extract just the actual response part
    
    # Method 1: Split by tool patterns and get the final part
    parts = re.split(r'Tool #\d+: [^\n\r]*[\n\r]*', text)
    
    # The last part should be the actual response
    if len(parts) > 1:
        cleaned = parts[-1].strip()
    else:
        cleaned = text.strip()
    
    # Method 2: If the above didn't work, try removing everything before the last tool call
    if not cleaned or 'Tool #' in cleaned:
        # Find the last tool call and get everything after it
        matches = list(re.finditer(r'Tool #\d+: [^\n\r]*[\n\r]*', text))
        if matches:
            last_match = matches[-1]
            cleaned = text[last_match.end():].strip()
        else:
            cleaned = text.strip()
    
    return cleaned

def call_agent_quietly(agent, message):
    """Call an agent and suppress tool output."""
    # Capture stdout to suppress tool call prints
    captured_output = io.StringIO()
    
    with redirect_stdout(captured_output):
        response = agent(message)
    
    return response

def perform_comedy_show(num_jokes=2):
    """Run a comedy show with our agent duo."""
    
    # Create agents
    setup_bot, punchline_bot, compere = create_agents()
    
    print("\n" + "="*60)
    print("WELCOME TO THE AI COMEDY CLUB!")
    print("="*60)
    
    # Compere introduces the show
    intro = call_agent_quietly(compere, "Welcome the audience to the show!")
    print(f"\nCompere: {clean_agent_output(intro)}")
    
    # Perform jokes
    for i in range(num_jokes):
        print(f"\n--- Joke #{i+1} ---")
        
        # Get a topic
        topic = suggest_topic()
        print(f"Topic: {topic}")
        
        # Setup Bot creates the setup
        setup_response = call_agent_quietly(setup_bot,
            f"Create a joke setup about {topic}. "
            f"Save it using the save_joke_setup tool."
        )
        print(f"Setup Bot: {clean_agent_output(setup_response)}")
        
        # Dramatic pause
        time.sleep(2)
        
        # Punchline Bot delivers the punchline
        punchline_response = call_agent_quietly(punchline_bot,
            "Get the current setup and deliver a punchline! "
            "Then save the performance."
        )
        print(f"Punchline Bot: {clean_agent_output(punchline_response)}")
        
        time.sleep(1)
    
    # Show finale
    print("\n" + "="*60)
    finale = call_agent_quietly(compere, "Wrap up the show! Check performance history.")
    print(f"Compere: {clean_agent_output(finale)}")
    
    # Display performance history
    print("\nPerformance History:")
    history = get_performance_history()
    for joke in history:
        print(f"  - {joke['setup'][:50]}... -> {joke['punchline'][:50]}...")
        print(f"    Rating: {joke['rating']}")

if __name__ == "__main__":
    import atexit
    import os
    
    # Register cleanup function
    def force_exit():
        import os
        import signal
        os._exit(0)  # Force immediate termination
    
    # Set a timer to force exit after show completes
    import threading
    timer = threading.Timer(90.0, force_exit)  # 90 second safety timeout
    timer.daemon = True
    timer.start()
    
    try:
        perform_comedy_show(num_jokes=2)
    finally:
        timer.cancel()  # Cancel timer if show completes normally
        
    # Exit cleanly
    print("\n🎭 Show complete! Thanks for watching!")
    import sys
    sys.exit(0)