"""
agents.py - Define the comedy duo agents

IMPORTANT: Agents are created lazily on first access to avoid blocking imports.
Edit agent_config.py to change prompts without breaking Flask.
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

# ============ LAZY AGENT CREATION ============
# Agents are created on first access to avoid blocking imports

_agents_initialized = False
_setup_bot = None
_punchline_bot = None
_compere = None

def _initialize_agents():
    """Create agents on first use. This avoids blocking Flask startup."""
    global _agents_initialized, _setup_bot, _punchline_bot, _compere
    
    if _agents_initialized:
        return
    
    print("✅ Creating comedy agents...")
    
    _setup_bot = Agent(
        model=comedy_model,
        tools=[
            save_joke_setup,
            get_audience_mood,
            suggest_topic
        ],
        max_tokens=SETUP_BOT_MAX_TOKENS,
        system_prompt=SETUP_BOT_PROMPT
    )
    
    _punchline_bot = Agent(
        model=comedy_model,
        tools=[
            get_current_setup,
            save_performance,
            get_audience_mood
        ],
        max_tokens=PUNCHLINE_BOT_MAX_TOKENS,
        system_prompt=PUNCHLINE_BOT_PROMPT
    )
    
    _compere = Agent(
        model=comedy_model,
        tools=[
            get_performance_history,
            get_audience_mood
        ],
        max_tokens=COMPERE_MAX_TOKENS,
        system_prompt=COMPERE_PROMPT
    )
    
    _agents_initialized = True
    print("✅ Agents ready: Setup Bot, Punchline Bot, and Compere!")

# ============ AGENT ACCESSORS ============
# These properties create agents on first access

@property
def setup_bot():
    """Get the Setup Bot agent (creates on first access)."""
    if not _agents_initialized:
        _initialize_agents()
    return _setup_bot

@property  
def punchline_bot():
    """Get the Punchline Bot agent (creates on first access)."""
    if not _agents_initialized:
        _initialize_agents()
    return _punchline_bot

@property
def compere():
    """Get the Compere agent (creates on first access)."""
    if not _agents_initialized:
        _initialize_agents()
    return _compere

# Module-level exports for backward compatibility
# These will trigger lazy initialization when accessed
class LazyAgent:
    """Wrapper that creates agent on first access."""
    def __init__(self, getter):
        self.getter = getter
    
    def __call__(self, *args, **kwargs):
        return self.getter()(*args, **kwargs)
    
    def __getattr__(self, name):
        return getattr(self.getter(), name)

# Export lazy wrappers
setup_bot = LazyAgent(lambda: _setup_bot if _agents_initialized else (_initialize_agents(), _setup_bot)[1])
punchline_bot = LazyAgent(lambda: _punchline_bot if _agents_initialized else (_initialize_agents(), _punchline_bot)[1])
compere = LazyAgent(lambda: _compere if _agents_initialized else (_initialize_agents(), _compere)[1])