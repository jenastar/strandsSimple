"""
tools.py - Define tools that agents can use

Tools are functions that agents can call to perform specific actions.
The @tool decorator makes them available to agents.
"""

from strands import tool

# Shared state for the comedy performance
performance_state = {
    "current_setup": None,
    "performance_history": [],
    "audience_mood": "neutral"
}

# ============ SETUP BOT TOOLS ============

@tool
def save_joke_setup(setup: str) -> str:
    """
    Save a joke setup for the punchline bot to respond to.
    
    Args:
        setup: The setup line for a joke
        
    Returns:
        Confirmation that the setup was saved
    """
    performance_state["current_setup"] = setup
    return f"Setup saved: '{setup}'"

@tool
def get_audience_mood() -> str:
    """
    Check the current mood of the audience.
    
    Returns:
        The current audience mood (excited, neutral, tough_crowd)
    """
    return performance_state["audience_mood"]

# ============ PUNCHLINE BOT TOOLS ============

@tool
def get_current_setup() -> str:
    """
    Get the current joke setup to respond to.
    
    Returns:
        The current joke setup, or a message if none exists
    """
    setup = performance_state["current_setup"]
    if setup:
        return setup
    return "No setup available - ask the setup bot to create one!"

@tool
def save_performance(setup: str, punchline: str, rating: str) -> str:
    """
    Save a complete joke performance to history.
    
    Args:
        setup: The joke setup
        punchline: The punchline delivered
        rating: How well it went (great, good, bombed)
        
    Returns:
        Confirmation message
    """
    performance_state["performance_history"].append({
        "setup": setup,
        "punchline": punchline,
        "rating": rating
    })
    
    # Update audience mood based on rating
    if rating == "great":
        performance_state["audience_mood"] = "excited"
    elif rating == "bombed":
        performance_state["audience_mood"] = "tough_crowd"
    else:
        performance_state["audience_mood"] = "neutral"
    
    # Clear current setup
    performance_state["current_setup"] = None
    
    return f"Performance saved! Rating: {rating}"

# ============ SHARED TOOLS ============

@tool
def get_performance_history() -> list:
    """
    Get the history of all jokes performed.
    
    Returns:
        List of all joke performances
    """
    return performance_state["performance_history"]

@tool
def suggest_topic() -> str:
    """
    Suggest a random topic for the next joke.
    
    Returns:
        A topic suggestion
    """
    import random
    topics = [
        "technology and programmers",
        "animals and pets", 
        "food and restaurants",
        "dating and relationships",
        "social media",
        "working from home",
        "online shopping",
        "fitness and gyms"
    ]
    return random.choice(topics)

print("✅ Tools defined: Comedy performance tools ready for agents")