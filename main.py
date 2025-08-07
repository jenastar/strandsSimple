#!/usr/bin/env python3
"""
main.py - Run the comedy show!

This demonstrates:
1. How agents use LLMs to generate responses
2. How agents use tools to interact
3. How to orchestrate multiple agents
"""

from agents import setup_bot, punchline_bot, compere
from tools import suggest_topic, get_performance_history
from audio import get_audio_player
import time

def print_with_delay(text, delay=1):
    """Print text with a delay for dramatic effect."""
    print(text)
    time.sleep(delay)

def perform_comedy_show(num_jokes=2, audio_enabled=True):
    """
    Run a comedy show with our agent duo.
    
    The agents will:
    1. Actually use the LLM to generate content
    2. Use tools to communicate
    3. Build on each other's work
    4. Speak their lines with TTS if audio is enabled
    """
    
    # Initialize audio if enabled
    audio = get_audio_player() if audio_enabled else None
    
    print("\n" + "="*60)
    print("🎭 WELCOME TO THE AI COMEDY CLUB! 🎭")
    print("="*60)
    
    if audio:
        audio.speak("Welcome to the A.I. Comedy Club!", 'narrator')
    
    # Compere introduces the show
    print_with_delay("\n🎤 Compere: Ladies and gentlemen...")
    intro = compere("Welcome the audience to the show and introduce our comedy duo!")
    print(f"🎤 Compere: {intro}")
    if audio:
        audio.speak(intro, 'compere')
    print_with_delay("")
    
    # Perform multiple jokes
    for i in range(num_jokes):
        print(f"\n--- Joke #{i+1} ---")
        
        # Get a topic suggestion
        topic = suggest_topic()
        print_with_delay(f"📝 Topic: {topic}", 0.5)
        if audio:
            audio.speak(f"Tonight's topic: {topic}", 'narrator')
        
        ################# SETUP BOT CALL #################
        print_with_delay("\n🎭 Setup Bot thinking...", 1)
        setup_response = setup_bot(
            f"Create a clever joke setup about {topic}. "
            f"Save it using the save_joke_setup tool."
        )
        print(f"🎭 Setup Bot: {setup_response}")
        if audio:
            audio.speak(setup_response, 'setup_bot')
        
        # Small pause for comedic timing
        print_with_delay("...", 2)
        if audio:
            audio.add_comedic_pause(1.5)
        
        ################# PUNCHLINE BOT CALL #################
        print_with_delay("🎪 Punchline Bot thinking...", 1)
        punchline_response = punchline_bot(
            "Get the current setup and deliver a hilarious punchline! "
            "Then save the performance with your rating."
        )
        print(f"🎪 Punchline Bot: {punchline_response}")
        if audio:
            audio.speak(punchline_response, 'punchline_bot')
            # Add audience reaction based on context
            if "excellent" in punchline_response.lower() or "great" in punchline_response.lower():
                audio.play_audience_reaction('applause')
            elif "okay" in punchline_response.lower():
                audio.play_audience_reaction('laugh')
            else:
                audio.play_audience_reaction('groan')
        
        # Audience reaction based on the rating
        print_with_delay("", 1)
        
    # Show finale
    print_with_delay("\n" + "="*60)
    print("🎊 SHOW FINALE 🎊")
    print("="*60)
    
    # Compere wraps up
    finale = compere(
        "Wrap up the show! Check the performance history and audience mood, "
        "then give a fun closing statement."
    )
    print(f"🎤 Compere: {finale}")
    if audio:
        audio.speak(finale, 'compere')
        audio.play_audience_reaction('applause')
    
    # Display performance summary
    print("\n" + "="*60)
    print("📊 TONIGHT'S PERFORMANCE")
    print("="*60)
    
    history = get_performance_history()
    if history:
        for i, joke in enumerate(history, 1):
            print(f"\nJoke {i}:")
            print(f"  Setup: {joke['setup']}")
            print(f"  Punchline: {joke['punchline']}")
            print(f"  Rating: {joke['rating']} ⭐")
    else:
        print("No jokes in history - something went wrong!")

def explain_architecture():
    """Explain how this demonstrates modular agent design."""
    print("\n" + "="*60)
    print("🔧 ARCHITECTURE EXPLANATION")
    print("="*60)
    print("""
What just happened:

1. MODEL (models.py):
   - Configured Ollama to use llama3.2:3b
   - The LLM generates all agent responses

2. TOOLS (tools.py):
   - Simple functions that agents can call
   - Enable communication between agents
   - Manage shared state

3. AGENTS (agents.py):
   - Each agent has its own personality (system prompt)
   - Each agent has specific tools it can use
   - Agents use the LLM to decide what to say and do

4. ORCHESTRATION (main.py):
   - We prompt agents with instructions
   - Agents use LLM + tools to complete tasks
   - Natural interaction emerges from the combination

Key Points:
✅ Agents are using real AI (Ollama) to generate responses
✅ Tools enable structured interaction between agents
✅ Clean separation: Model | Tools | Agents | Orchestration
✅ Easy to extend: Add new tools, agents, or change models
    """)

if __name__ == "__main__":
    import sys
    
    # Check for command line arguments
    audio_enabled = "--no-audio" not in sys.argv
    
    print("🚀 Starting Comedy Show...")
    print("(Using Ollama LLM for actual AI-generated comedy)")
    if audio_enabled:
        print("🔊 Audio is ENABLED - You'll hear the show!")
    else:
        print("🔇 Audio is DISABLED (use --no-audio flag to disable)")
    
    try:
        # Run the show
        perform_comedy_show(num_jokes=2, audio_enabled=audio_enabled)
        
        # Explain the architecture
        explain_architecture()
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\nMake sure:")
        print("1. Ollama is running (docker container)")
        print("2. The llama3.2:3b model is installed")
        print("3. Ollama is accessible on port 32768")
        if audio_enabled:
            print("4. pyttsx3 is installed (pip install pyttsx3)")