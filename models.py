"""
models.py - Define the LLM model to use

This shows how to configure Ollama with Strands.
"""

from strands.models.ollama import OllamaModel

# Configure the Ollama model
# This connects to your local Ollama instance
comedy_model = OllamaModel(
    host="http://localhost:32768",  # Your Ollama container
    model_id="llama3.2:3b",         # The model we have installed
    temperature=0.8,                # Higher for more creative responses
    max_tokens=200                  # Keep responses concise
)

print("✅ Model configured: Using Ollama llama3.2:3b for comedy generation")