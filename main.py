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
    """Extract clean message from agent response."""
    # Convert response to string (uses AgentResult.__str__())
    text = str(response)
    
    # Import here to get current value
    from models import MODEL_CHOICE
    
    # Only apply cleanup for Ollama model
    if MODEL_CHOICE == "ollama":
        # Remove Tool # patterns
        if 'Tool #' in text:
            parts = re.split(r'Tool #\d+: [^\n\r]*[\n\r]*', text)
            if len(parts) > 1:
                text = parts[-1].strip()
        
        # Remove JSON tool call artifacts from Ollama
        # Pattern: {"name": "tool_name", "parameters": {...}}
        if '{"name"' in text:
            # Remove complete JSON objects that look like tool calls
            text = re.sub(r'\{"name"\s*:\s*"[^"]+"\s*,\s*"parameters[^}]*\}+', '', text)
            
            # Also remove malformed JSON patterns (missing quotes, etc)
            text = re.sub(r'\{"name":[^}]+\}', '', text)
            
            # Clean up any remaining fragments
            lines = []
            for line in text.split('\n'):
                # Skip lines that are just JSON fragments
                if not (line.strip().startswith('{') and '"name"' in line):
                    if line.strip() and not line.strip() == '}':
                        lines.append(line)
            
            text = '\n'.join(lines).strip()
    
    return text if text else "[Processing...]"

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
            f"Only output the setup line, nothing else."
        )
        print(f"Setup Bot: {clean_agent_output(setup_response)}")
        
        # Dramatic pause
        time.sleep(2)
        
        # Punchline Bot delivers the punchline
        punchline_response = call_agent_quietly(punchline_bot,
            "Get the current setup and deliver a funny punchline. "
            "Only output the punchline text, nothing else."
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