"""
Comedy Show Tools - Clean demonstration of Strands tools

Tools are simple functions decorated with @strands_agent_tool.
They enable agents to interact and share state.
"""

from strands import strands_agent_tool
import random

# Shared state between agents
current_setup = None
performance_history = []
audience_mood = "excited"

@strands_agent_tool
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

@strands_agent_tool  
def save_joke_setup(setup: str) -> str:
    """Save the joke setup for the punchline bot."""
    global current_setup
    current_setup = setup
    return f"Setup saved: {setup}"

@strands_agent_tool
def get_current_setup() -> str:
    """Get the current joke setup."""
    return current_setup if current_setup else "No setup available"

@strands_agent_tool
def save_performance(setup: str, punchline: str, rating: str = "good") -> str:
    """Save a complete joke performance."""
    global performance_history
    performance_history.append({
        "setup": setup,
        "punchline": punchline,
        "rating": rating
    })
    return f"Performance saved with rating: {rating}"

@strands_agent_tool
def get_performance_history() -> list:
    """Get the history of all performances."""
    return performance_history

@strands_agent_tool
def get_audience_mood() -> str:
    """Check the current audience mood."""
    global audience_mood
    moods = ["excited", "engaged", "amused", "laughing", "applauding"]
    audience_mood = random.choice(moods)
    return f"Audience is {audience_mood}"