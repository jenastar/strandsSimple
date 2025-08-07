#!/usr/bin/env python3
"""
Simple test to verify agents are using the LLM
"""

from agents import setup_bot

print("Testing Setup Bot with a simple prompt...")
print("="*50)

# Ask the agent a simple question (no tools needed)
response = setup_bot("Tell me a joke about Python programming in one sentence.")

print(f"Setup Bot says: {response}")
print("\n✅ If you see a joke above, the LLM is working!")