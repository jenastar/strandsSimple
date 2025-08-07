# StrandsSimple - Comedy Show Demo

A clean demonstration of the Strands agent framework showing how easy it is to create collaborative AI agents.

## What This Shows

- **Simple Agent Definition**: Agents are just a model + tools + prompt
- **Modular Tools**: Tools are decorated functions that agents can call
- **Agent Collaboration**: Agents share state through tools
- **Clean Architecture**: Minimal code, maximum clarity

## Project Structure

```
strandsSimple/
├── models.py          # Model configuration (Ollama)
├── tools_clean.py     # Tool definitions (shared functions)
├── agents_clean.py    # Agent definitions (3 comedy bots)
├── main_clean.py      # Orchestration example
└── web_app_clean.py   # Web UI with browser audio
```

## The Simplicity

### Define a Tool (tools_clean.py)
```python
@strands_agent_tool
def save_joke_setup(setup: str) -> str:
    """Save the joke setup for the punchline bot."""
    global current_setup
    current_setup = setup
    return f"Setup saved: {setup}"
```

### Define an Agent (agents_clean.py)
```python
setup_bot = Agent(
    model=comedy_model,
    tools=[save_joke_setup, get_audience_mood, suggest_topic],
    system_prompt="You are Setup Bot, create joke setups..."
)
```

### Use Agents (main_clean.py)
```python
# Agents collaborate through tools
setup_bot("Create a joke setup about technology")
punchline_bot("Get the setup and deliver a punchline")
```

## Running the Demo

### CLI Version
```bash
python main_clean.py
```

### Web Version with Audio
```bash
python web_app_clean.py
# Open http://localhost:5555
```

## Key Concepts Demonstrated

1. **Agents are simple** - Just model + tools + prompt
2. **Tools are modular** - Decorated functions agents can call
3. **State is shared** - Tools manage shared state between agents
4. **Orchestration is clean** - Just call agents with prompts

## Requirements

- Python 3.8+
- Ollama running locally with llama3.2:3b model
- Flask (for web UI)

## Installation

```bash
# Install dependencies
pip install strands flask flask-cors

# Pull the Ollama model
ollama pull llama3.2:3b

# Run the demo
python main_clean.py
```

## The Magic

The entire comedy show is just:
- 3 agents (45 lines)
- 7 tools (65 lines)  
- 1 orchestrator (60 lines)

That's it! No complex frameworks, no boilerplate, just clean agent collaboration.