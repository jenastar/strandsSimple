# Safe Editing Guide for Comedy Show

## Why Flask Keeps Breaking

The Flask server breaks when agents are created at module import time because:
1. Python executes ALL module-level code when importing
2. Creating Strands agents connects to Ollama/LLM services (blocking operation)
3. Flask can't start while waiting for agents to initialize

## Safe Way to Edit Prompts

### ✅ DO: Edit `agent_config.py`
```python
# agent_config.py - Safe to edit anytime!
SETUP_BOT_PROMPT = """Your new prompt here..."""
PUNCHLINE_BOT_PROMPT = """Your new prompt here..."""
COMPERE_PROMPT = """Your new prompt here..."""
```

### ❌ DON'T: Edit agents directly in `agents.py`
```python
# BAD - This runs at import time and blocks Flask!
setup_bot = Agent(
    system_prompt="new prompt"  # DON'T EDIT HERE
)
```

## Safe File Structure

```
strandsSimple/
├── agent_config.py     # ✅ EDIT THIS - Contains all prompts and settings
├── agents_safe.py      # ✅ USE THIS - Lazy initialization (won't block)
├── agents.py           # ⚠️  LEGACY - Keep for backward compatibility
├── web_app.py          # Uses deferred imports (safe)
└── main.py             # CLI version (can use direct imports)
```

## How to Make Changes Safely

### 1. To change prompts or agent behavior:
```bash
# Edit the configuration file
vim agent_config.py

# Change any prompt you want
SETUP_BOT_PROMPT = """New improved prompt..."""

# Restart Flask - it will use new prompts
python web_app.py
```

### 2. To use the safer agent system:
```python
# In web_app.py, change:
from agents import setup_bot, punchline_bot, compere

# To:
from agents_safe import init_all_agents
setup_bot, punchline_bot, compere = init_all_agents()
```

### 3. To add text cleanup:
Edit the `clean_agent_output()` function in `web_app.py`

## Testing Changes

```bash
# 1. Kill any running Flask servers
pkill -f web_app

# 2. Start fresh
uv run python web_app.py

# 3. Test connection
curl http://localhost:5555

# 4. If it hangs, you have a blocking import!
```

## Quick Fixes When Broken

If Flask stops working after changes:

```bash
# Revert to last working commit
git checkout 5cea531 -- web_app.py agents.py

# Or use the safe version
cp agents_safe.py agents.py
```

## Key Rules

1. **NEVER** create Agent objects at module level
2. **ALWAYS** defer agent imports in web_app.py
3. **EDIT** agent_config.py for prompt changes
4. **TEST** with curl after changes to ensure Flask starts

## Example: Adding New Cleanup Rules

```python
# web_app.py - safe to edit the cleanup function
def clean_agent_output(text):
    # Add your new cleanup rules here
    text = text.replace("unwanted phrase", "")
    return text
```

This won't break Flask because it's just a function, not a blocking import!