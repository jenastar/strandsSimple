# Strands Agents Demo

## 1. Simple Agent Definition (`agents.py`)

```python
from strands import Agent

setup_bot = Agent(
    model=comedy_model,
    tools=[save_joke_setup, get_audience_mood, suggest_topic],
    system_prompt="You are Setup Bot, one half of a comedy duo..."
)
```

## 2. Easy Tool Creation (`tools.py`)

```python
@tool
def save_joke_setup(setup: str) -> str:
    """Save a joke setup for the punchline bot to use."""
    global current_setup
    current_setup = setup
    return f"Setup saved: {setup}"
```

## 3. Model Flexibility (`models.py`)

Switch between models with one line:

```python
MODEL_CHOICE = "gpt-4o-mini"  # Options: "ollama", "gpt-4o-mini"
```

## 4. Minimal Prompting

Agents understand their role from system prompts:

```python
# Instead of: "Create a joke setup about {topic} and save it using save_joke_setup tool"
# Just say:
setup_bot("Create a funny joke setup about {topic}")
```

## 5. Multi-Agent Pattern (`comedy_multiagent.py`)

Agents as tools - the official Strands pattern:

```python
@tool
def setup_comedian(instruction: str) -> str:
    """A comedian who creates joke setups"""
    agent = Agent(model=comedy_model, tools=[...])
    return str(agent(instruction))

# Orchestrator uses agent-tools
director = Agent(
    model=comedy_model,
    tools=[setup_comedian, punchline_comedian, compere]
)

# One instruction runs everything
director("Run a complete comedy show")
```