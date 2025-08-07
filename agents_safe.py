"""
agents_safe.py - Safe agent creation that won't block Flask

This is a safer alternative to agents.py that uses lazy initialization.
To edit prompts, modify agent_config.py
"""

from strands import Agent
from models import comedy_model
from tools import (
    save_joke_setup,
    get_audience_mood,
    get_current_setup,
    save_performance,
    get_performance_history,
    suggest_topic
)
from agent_config import (
    SETUP_BOT_PROMPT,
    PUNCHLINE_BOT_PROMPT,
    COMPERE_PROMPT,
    SETUP_BOT_MAX_TOKENS,
    PUNCHLINE_BOT_MAX_TOKENS,
    COMPERE_MAX_TOKENS
)

# Storage for lazy-created agents
_agents = {}

def get_setup_bot():
    """Get or create the Setup Bot agent."""
    if 'setup_bot' not in _agents:
        print("Creating Setup Bot...")
        _agents['setup_bot'] = Agent(
            model=comedy_model,
            tools=[
                save_joke_setup,
                get_audience_mood,
                suggest_topic
            ],
            max_tokens=SETUP_BOT_MAX_TOKENS,
            system_prompt=SETUP_BOT_PROMPT
        )
    return _agents['setup_bot']

def get_punchline_bot():
    """Get or create the Punchline Bot agent."""
    if 'punchline_bot' not in _agents:
        print("Creating Punchline Bot...")
        _agents['punchline_bot'] = Agent(
            model=comedy_model,
            tools=[
                get_current_setup,
                save_performance,
                get_audience_mood
            ],
            max_tokens=PUNCHLINE_BOT_MAX_TOKENS,
            system_prompt=PUNCHLINE_BOT_PROMPT
        )
    return _agents['punchline_bot']

def get_compere():
    """Get or create the Compere agent."""
    if 'compere' not in _agents:
        print("Creating Compere...")
        _agents['compere'] = Agent(
            model=comedy_model,
            tools=[
                get_performance_history,
                get_audience_mood
            ],
            max_tokens=COMPERE_MAX_TOKENS,
            system_prompt=COMPERE_PROMPT
        )
    return _agents['compere']

def init_all_agents():
    """Initialize all agents and return them as a tuple."""
    return get_setup_bot(), get_punchline_bot(), get_compere()