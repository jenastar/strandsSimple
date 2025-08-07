#!/usr/bin/env python3
"""
Comedy Show Demo - Clean demonstration of orchestrating Strands agents

Shows how agents collaborate using tools to share information.
"""

from agents import create_agents
from tools import suggest_topic, get_performance_history
import time

def perform_comedy_show(num_jokes=2):
    """Run a comedy show with our agent duo."""
    
    # Create agents
    setup_bot, punchline_bot, compere = create_agents()
    
    print("\n" + "="*60)
    print("🎭 WELCOME TO THE AI COMEDY CLUB! 🎭")
    print("="*60)
    
    # Compere introduces the show
    intro = compere("Welcome the audience to the show!")
    print(f"\n🎤 Compere: {intro}")
    
    # Perform jokes
    for i in range(num_jokes):
        print(f"\n--- Joke #{i+1} ---")
        
        # Get a topic
        topic = suggest_topic()
        print(f"Topic: {topic}")
        
        # Setup Bot creates the setup
        setup_response = setup_bot(
            f"Create a joke setup about {topic}. "
            f"Save it using the save_joke_setup tool."
        )
        print(f"🎭 Setup Bot: {setup_response}")
        
        # Dramatic pause
        time.sleep(2)
        
        # Punchline Bot delivers the punchline
        punchline_response = punchline_bot(
            "Get the current setup and deliver a punchline! "
            "Then save the performance."
        )
        print(f"🎬 Punchline Bot: {punchline_response}")
        
        time.sleep(1)
    
    # Show finale
    print("\n" + "="*60)
    finale = compere("Wrap up the show! Check performance history.")
    print(f"🎤 Compere: {finale}")
    
    # Display performance history
    print("\n📊 Performance History:")
    history = get_performance_history()
    for joke in history:
        print(f"  • {joke['setup'][:50]}... → {joke['punchline'][:50]}...")
        print(f"    Rating: {joke['rating']}")

if __name__ == "__main__":
    perform_comedy_show(num_jokes=2)