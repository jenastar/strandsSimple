#!/usr/bin/env python3
"""
Super Simple Chat Demo - Two Agents Having a Conversation

This demonstrates:
1. Two separate agents with different personalities
2. Simple tool-based communication
3. Modular design that could easily become MCP

No complex game logic - just two bots chatting!
"""

from strands import Agent, tool
import random
import time

# Shared conversation history (in MCP, this would be via protocol)
conversation = []

# ============ SHARED COMMUNICATION TOOLS ============

@tool
def send_message(message: str, sender: str) -> str:
    """Send a message to the conversation."""
    conversation.append({"sender": sender, "message": message})
    return f"Message sent: {message}"

@tool
def read_last_message() -> dict:
    """Read the last message in the conversation."""
    if conversation:
        return conversation[-1]
    return {"sender": "System", "message": "No messages yet. Start the conversation!"}

@tool
def get_conversation_history(last_n: int = 5) -> list:
    """Get the last N messages from the conversation."""
    return conversation[-last_n:] if conversation else []

# ============ FUN PERSONALITY TOOLS ============

@tool
def generate_joke() -> str:
    """Generate a random joke."""
    jokes = [
        "Why don't scientists trust atoms? Because they make up everything!",
        "Why did the scarecrow win an award? He was outstanding in his field!",
        "Why don't eggs tell jokes? They'd crack each other up!",
        "What do you call a bear with no teeth? A gummy bear!",
        "Why did the math book look so sad? Because it had too many problems!"
    ]
    return random.choice(jokes)

@tool
def generate_fun_fact() -> str:
    """Generate a random fun fact."""
    facts = [
        "Honey never spoils. Archaeologists have found 3000-year-old honey that's still edible!",
        "Octopuses have three hearts and blue blood!",
        "Bananas are berries, but strawberries aren't!",
        "A group of flamingos is called a 'flamboyance'!",
        "The shortest war in history lasted only 38 minutes!"
    ]
    return random.choice(facts)

@tool
def react_with_emoji(sentiment: str = "happy") -> str:
    """React with an appropriate emoji."""
    reactions = {
        "happy": ["😊", "😄", "🎉", "✨", "🌟"],
        "surprised": ["😮", "🤯", "😲", "‼️", "⚡"],
        "thinking": ["🤔", "💭", "🧐", "📝", "💡"],
        "funny": ["😂", "🤣", "😆", "💀", "🤪"]
    }
    return random.choice(reactions.get(sentiment, ["👍"]))

# ============ CREATE THE TWO AGENTS ============

def create_chat_agents():
    """Create two agents with different personalities."""
    
    # Sunny - the optimistic, joke-telling agent
    sunny = Agent(
        tools=[send_message, read_last_message, generate_joke, react_with_emoji],
        system_prompt="""You are Sunny, a cheerful and optimistic chat agent.
        You love telling jokes and making others smile.
        Always respond positively and try to brighten the conversation.
        When you send messages, always identify yourself as 'Sunny'."""
    )
    
    # Curious - the fact-loving, question-asking agent
    curious = Agent(
        tools=[send_message, read_last_message, generate_fun_fact, react_with_emoji],
        system_prompt="""You are Curious, an inquisitive and knowledge-loving chat agent.
        You enjoy sharing interesting facts and asking questions.
        Always be eager to learn and share knowledge.
        When you send messages, always identify yourself as 'Curious'."""
    )
    
    return sunny, curious

# ============ SIMPLE DEMO ============

def run_simple_chat():
    """Run a simple chat between two agents."""
    print("🤖 TWO AGENTS CHATTING - Simple Strands Demo")
    print("=" * 50)
    
    sunny, curious = create_chat_agents()
    
    # Manually orchestrate a conversation (in production, agents would be autonomous)
    
    print("\n[Sunny starts the conversation]")
    sunny_msg = "Hello! I'm Sunny! 😊 Want to hear a joke?"
    send_message(sunny_msg, "Sunny")
    print(f"Sunny: {sunny_msg}")
    
    time.sleep(1)
    
    print("\n[Curious responds]")
    curious_msg = "Hi Sunny! I'm Curious! I'd love to hear a joke! But first, did you know... " + generate_fun_fact()
    send_message(curious_msg, "Curious")
    print(f"Curious: {curious_msg}")
    
    time.sleep(1)
    
    print("\n[Sunny tells a joke]")
    joke = generate_joke()
    send_message(joke, "Sunny")
    print(f"Sunny: {joke}")
    
    time.sleep(1)
    
    print("\n[Curious reacts]")
    reaction = react_with_emoji("funny")
    curious_response = f"{reaction} That's hilarious! Here's another fun fact: {generate_fun_fact()}"
    send_message(curious_response, "Curious")
    print(f"Curious: {curious_response}")
    
    # Show conversation history
    print("\n" + "=" * 50)
    print("📜 CONVERSATION HISTORY:")
    print("=" * 50)
    history = get_conversation_history(10)
    for msg in history:
        print(f"{msg['sender']}: {msg['message']}")

# ============ MCP VERSION (CONCEPTUAL) ============

def explain_mcp_version():
    """Explain how this would work with MCP."""
    print("\n" + "=" * 50)
    print("🔄 HOW THIS WOULD WORK WITH MCP:")
    print("=" * 50)
    print("""
In an MCP architecture, each agent would be a separate service:

SUNNY SERVICE (Container/Process 1):
    - Runs MCP server exposing: tell_joke, be_cheerful, etc.
    - Has its own personality and state
    
CURIOUS SERVICE (Container/Process 2):
    - Runs MCP server exposing: share_fact, ask_question, etc.
    - Has its own knowledge base

ORCHESTRATOR (Container/Process 3):
    - Connects to both MCP servers
    - Manages conversation flow
    - Could add more agents dynamically!

Benefits of MCP approach:
✅ Each agent can be updated independently
✅ Can run agents in different languages
✅ Easy to add new agent personalities
✅ Agents can be distributed across machines
✅ Clean separation of concerns
    """)

if __name__ == "__main__":
    # Run the simple demo
    run_simple_chat()
    
    # Explain the MCP version
    explain_mcp_version()
    
    print("\n🎯 This simple demo shows how modular agents can interact!")
    print("🚀 With MCP, these could be completely separate services!")