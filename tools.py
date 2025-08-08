"""
Comedy Show Tools - Clean demonstration of Strands tools

Tools are simple functions decorated with @tool.
They enable agents to interact and share state.
"""

from strands import tool
import random

# Shared state between agents
current_setup = None
performance_history = []
audience_mood = "excited"

@tool
def suggest_topic() -> str:
    """Suggest a random topic for comedy."""
    topics = [
        "technology and programmers",
        "coffee shops",
        "online shopping", 
        "working from home",
        "social media",
        "food delivery apps",
        "video calls",
        "passwords",
        "autocorrect",
        "wifi problems"
    ]
    return random.choice(topics)

@tool  
def save_joke_setup(setup: str) -> str:
    """Save the joke setup for the punchline bot."""
    global current_setup
    current_setup = setup
    return f"Setup saved: {setup}"

@tool
def get_current_setup() -> str:
    """Get the current joke setup."""
    return current_setup if current_setup else "No setup available"

@tool
def save_performance(punchline: str) -> str:
    """Save the punchline for the current joke."""
    global performance_history, current_setup
    if current_setup:
        performance_history.append({
            "setup": current_setup,
            "punchline": punchline,
            "rating": "good"
        })
        return "Performance saved"
    return "No setup to save"

@tool
def get_performance_history() -> list:
    """Get the history of all performances."""
    return performance_history

@tool
def get_audience_mood() -> str:
    """Check the current audience mood."""
    global audience_mood
    moods = ["excited", "engaged", "amused", "laughing", "applauding"]
    audience_mood = random.choice(moods)
    return f"Audience is {audience_mood}"