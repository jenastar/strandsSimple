#!/usr/bin/env python3
"""
🎭 COMEDY DUO - Two Agents Performing Stand-up Together

Setup Bot: Sets up the jokes
Punchline Bot: Delivers the punchlines

Simple, fun, and shows modular agent cooperation!
"""

from strands import Agent, tool
import time
import random

# Shared state for the comedy routine
current_setup = None
performance_history = []

# ============ SETUP BOT TOOLS ============

@tool
def create_setup(topic: str = "random") -> str:
    """Create a joke setup based on a topic."""
    global current_setup
    
    setups = {
        "animals": [
            "Why don't oysters share?",
            "What do you call a bear with no teeth?",
            "Why don't ants get sick?",
            "What do you call a fish wearing a crown?"
        ],
        "food": [
            "What did the grape say when it got stepped on?",
            "Why did the cookie go to the doctor?",
            "What do you call cheese that isn't yours?",
            "Why did the tomato turn red?"
        ],
        "tech": [
            "Why do programmers prefer dark mode?",
            "How many programmers does it take to change a light bulb?",
            "Why did the computer go to therapy?",
            "What's a computer's favorite snack?"
        ],
        "random": [
            "Why don't scientists trust atoms?",
            "What do you call a fake noodle?",
            "Why did the scarecrow win an award?",
            "What's the best thing about Switzerland?"
        ]
    }
    
    category = topic if topic in setups else "random"
    current_setup = random.choice(setups[category])
    
    return current_setup

@tool
def wait_for_audience() -> str:
    """Build suspense before the punchline."""
    reactions = [
        "*drums fingers on mic stand*",
        "*looks at audience expectantly*",
        "*raises eyebrows*",
        "*pauses for effect*",
        "*grins mischievously*"
    ]
    return random.choice(reactions)

# ============ PUNCHLINE BOT TOOLS ============

@tool  
def deliver_punchline() -> str:
    """Deliver the punchline for the current setup."""
    global current_setup, performance_history
    
    if not current_setup:
        return "Wait, what was the setup again? 🤔"
    
    punchlines = {
        "Why don't oysters share?": "Because they're shellfish! 🦪",
        "What do you call a bear with no teeth?": "A gummy bear! 🐻",
        "Why don't ants get sick?": "Because they have little anty-bodies! 🐜",
        "What do you call a fish wearing a crown?": "Your Royal High-ness! 👑🐠",
        
        "What did the grape say when it got stepped on?": "Nothing, it just let out a little wine! 🍇",
        "Why did the cookie go to the doctor?": "Because it felt crumbly! 🍪",
        "What do you call cheese that isn't yours?": "Nacho cheese! 🧀",
        "Why did the tomato turn red?": "Because it saw the salad dressing! 🍅",
        
        "Why do programmers prefer dark mode?": "Because light attracts bugs! 💻",
        "How many programmers does it take to change a light bulb?": "None, that's a hardware problem! 💡",
        "Why did the computer go to therapy?": "It had too many bytes of emotional baggage! 🖥️",
        "What's a computer's favorite snack?": "Microchips! 🍟",
        
        "Why don't scientists trust atoms?": "Because they make up everything! ⚛️",
        "What do you call a fake noodle?": "An impasta! 🍝",
        "Why did the scarecrow win an award?": "He was outstanding in his field! 🌾",
        "What's the best thing about Switzerland?": "I don't know, but the flag is a big plus! 🇨🇭"
    }
    
    punchline = punchlines.get(current_setup, "I forgot the punchline! 😅")
    
    # Save to history
    performance_history.append({
        "setup": current_setup,
        "punchline": punchline
    })
    
    # Clear current setup
    current_setup = None
    
    return punchline

@tool
def audience_reaction() -> str:
    """Generate audience reaction."""
    reactions = [
        "😂 *audience laughs*",
        "🤣 *crowd goes wild*",
        "😆 *scattered chuckles*",
        "👏 *applause*",
        "😄 *everyone's smiling*",
        "💀 *dying of laughter*"
    ]
    return random.choice(reactions)

@tool
def take_a_bow() -> str:
    """Take a bow after a good joke."""
    bows = [
        "*takes a deep bow* Thank you, thank you!",
        "*tips hat* You've been wonderful!",
        "*waves to crowd* We're here all week!",
        "*high-fives partner* Nailed it!",
        "*does a little dance* That's comedy gold!"
    ]
    return random.choice(bows)

# ============ CREATE THE COMEDY DUO ============

def create_comedy_duo():
    """Create the two comedy agents."""
    
    setup_bot = Agent(
        tools=[create_setup, wait_for_audience],
        system_prompt="You are the Setup Bot in a comedy duo. Your job is to create perfect joke setups."
    )
    
    punchline_bot = Agent(
        tools=[deliver_punchline, audience_reaction, take_a_bow],
        system_prompt="You are the Punchline Bot in a comedy duo. Your job is to deliver killer punchlines."
    )
    
    return setup_bot, punchline_bot

# ============ THE SHOW ============

def perform_comedy_show(num_jokes=3):
    """Perform a comedy show!"""
    
    print("\n🎭 WELCOME TO THE COMEDY DUO SHOW! 🎭")
    print("Featuring: Setup Bot & Punchline Bot")
    print("=" * 50)
    
    setup_bot, punchline_bot = create_comedy_duo()
    
    topics = ["animals", "food", "tech", "random"]
    
    for i in range(num_jokes):
        print(f"\n--- Joke #{i+1} ---")
        
        # Setup bot creates the setup
        topic = random.choice(topics)
        print(f"\n🎤 Setup Bot: *approaches mic*")
        time.sleep(1)
        
        setup = create_setup(topic)
        print(f"🎤 Setup Bot: \"{setup}\"")
        time.sleep(2)
        
        # Build suspense
        suspense = wait_for_audience()
        print(f"🎤 Setup Bot: {suspense}")
        time.sleep(2)
        
        # Punchline bot delivers
        print(f"\n🎪 Punchline Bot: *jumps in excitedly*")
        time.sleep(1)
        
        punchline = deliver_punchline()
        print(f"🎪 Punchline Bot: \"{punchline}\"")
        time.sleep(1)
        
        # Audience reacts
        reaction = audience_reaction()
        print(f"\n{reaction}")
        time.sleep(1)
        
        # Take a bow
        if "wild" in reaction or "applause" in reaction:
            bow = take_a_bow()
            print(f"🎪 Punchline Bot: {bow}")
        
        time.sleep(2)
    
    # Show finale
    print("\n" + "=" * 50)
    print("🎊 SHOW FINALE 🎊")
    print("=" * 50)
    print("🎤 Setup Bot: \"Thank you all for coming!\"")
    print("🎪 Punchline Bot: \"You've been an amazing audience!\"")
    print("🎤🎪 Both: \"GOODNIGHT!\"")
    print("\n*Curtain falls* 🎭")
    
    # Show summary
    print("\n" + "=" * 50)
    print("📊 Tonight's Jokes:")
    print("=" * 50)
    for i, joke in enumerate(performance_history[-num_jokes:], 1):
        print(f"{i}. {joke['setup']}")
        print(f"   → {joke['punchline']}\n")

# ============ MCP ARCHITECTURE EXPLANATION ============

def explain_mcp_architecture():
    """Show how this would work with MCP."""
    print("\n" + "=" * 50)
    print("🔧 WITH MCP ARCHITECTURE:")
    print("=" * 50)
    print("""
    ┌─────────────────┐         ┌──────────────────┐
    │   SETUP BOT     │   MCP   │  PUNCHLINE BOT   │
    │   Container     │<------->│    Container     │
    │                 │         │                  │
    │ - create_setup  │         │ - deliver_       │
    │ - wait_for_    │         │   punchline      │
    │   audience      │         │ - audience_      │
    │                 │         │   reaction       │
    └─────────────────┘         └──────────────────┘
              ↑                          ↑
              └──────────┬───────────────┘
                         │
                  ┌──────────────┐
                  │ ORCHESTRATOR │
                  │              │
                  │ Manages show │
                  │    timing    │
                  └──────────────┘
    
    Each bot could:
    - Run in its own container
    - Be written in different languages
    - Scale independently
    - Be replaced/updated without affecting the other
    """)

if __name__ == "__main__":
    # Perform the show!
    perform_comedy_show(num_jokes=3)
    
    # Explain MCP version
    explain_mcp_architecture()
    
    print("\n✨ That's all folks! Hope you enjoyed the show! ✨\n")