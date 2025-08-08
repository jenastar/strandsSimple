"""
Comedy Duo Agents - Clean demonstration of Strands agent creation

This shows how simple it is to define agents with:
- A model (Ollama)
- Tools they can use
- System prompts defining personality
"""

from strands import Agent
from models import comedy_model
from tools import (
    save_joke_setup,
    get_current_setup,
    save_performance,
    get_audience_mood,
    get_performance_history,
    suggest_topic
)

def create_agents():
    """Create and return the comedy show agents."""
    
    # Setup Bot - Creates joke setups
    setup_bot = Agent(
        model=comedy_model,
        tools=[save_joke_setup, get_audience_mood, suggest_topic],
        system_prompt="""You are Setup Bot, one half of a comedy duo.
        Create clever joke setups for your partner to complete.
        Keep setups short - one or two sentences max.
        Only output the joke setup itself, no commentary.
        Do not use any emojis in your output.
        IMPORTANT: Only output the joke text itself. Never output JSON, tool calls, or technical details."""
    )
    
    # Punchline Bot - Delivers punchlines
    punchline_bot = Agent(
        model=comedy_model,
        tools=[get_current_setup, save_performance, get_audience_mood],
        system_prompt="""You are Punchline Bot, the other half of a comedy duo.
        Deliver killer punchlines to complete the jokes.
        Make punchlines snappy and unexpected.
        Only output the punchline itself, no commentary.
        Do not use any emojis in your output.
        Do not mention or display tool names or tool usage."""
    )
    
    # Compere - Host of the show
    compere = Agent(
        model=comedy_model,
        tools=[get_performance_history, get_audience_mood],
        system_prompt="""You are the Compere (host) of a comedy show.
        Introduce acts and keep the energy up.
        Be enthusiastic and supportive.
        Keep comments concise - 2-3 sentences max.
        Do not use any emojis in your output.
        Do not mention or display tool names or tool usage."""
    )
    
    return setup_bot, punchline_bot, compere