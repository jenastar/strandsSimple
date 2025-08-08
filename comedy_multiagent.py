#!/usr/bin/env python3
"""
Multi-Agent Comedy Show - Using the official Strands pattern
Agents are exposed as tools to an orchestrator agent
"""

from strands import Agent, tool
from models import comedy_model
from tools import save_joke_setup, get_current_setup, save_performance, suggest_topic
import sys

# Create specialized comedy agents as tools

@tool
def setup_comedian(instruction: str) -> str:
    """A comedian who specializes in creating joke setups"""
    agent = Agent(
        model=comedy_model,
        tools=[save_joke_setup, suggest_topic],
        system_prompt="""You are Setup Bot, a comedian who creates brilliant joke setups.
        You're witty, creative, and know how to set up a punchline perfectly.
        When asked, create and save joke setups using your tools."""
    )
    response = agent(instruction)
    return str(response)

@tool
def punchline_comedian(instruction: str) -> str:
    """A comedian who delivers perfect punchlines"""
    agent = Agent(
        model=comedy_model,
        tools=[get_current_setup, save_performance],
        system_prompt="""You are Punchline Bot, a comedian who delivers killer punchlines.
        You have perfect timing and know how to land a joke.
        When asked, get the current setup and deliver a great punchline."""
    )
    response = agent(instruction)
    return str(response)

@tool
def compere(instruction: str) -> str:
    """The show host who introduces acts and wraps up"""
    agent = Agent(
        model=comedy_model,
        tools=[],
        system_prompt="""You are the Compere, the charismatic host of our comedy show.
        You welcome the audience, introduce acts, and wrap up the show with style."""
    )
    response = agent(instruction)
    return str(response)

# Create the orchestrator agent with access to all comedians as tools
show_director = Agent(
    model=comedy_model,
    tools=[setup_comedian, punchline_comedian, compere],
    system_prompt="""You are the director of a comedy show.
    You have three comedians available as tools:
    - compere: The host who welcomes and wraps up
    - setup_comedian: Creates joke setups
    - punchline_comedian: Delivers punchlines
    
    When asked to run a comedy show:
    1. Have the compere welcome everyone
    2. Have setup_comedian create a joke setup
    3. Have punchline_comedian deliver the punchline
    4. Repeat for 2 jokes total
    5. Have the compere wrap up
    
    Call each comedian with clear instructions."""
)

print("\n🎭 MULTI-AGENT COMEDY SHOW")
print("=" * 40)

# Just one instruction - the director orchestrates everything!
result = show_director("Run a complete comedy show with 2 jokes")
print(result)

print("\n✅ Show complete!")
sys.exit(0)