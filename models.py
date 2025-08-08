"""
models.py - Modular model configuration

This demonstrates how easy it is to switch between model providers in Strands.
Just change MODEL_CHOICE to switch between Ollama and OpenAI.
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# ============================================
# CHANGE THIS TO SWITCH MODELS
# ============================================
MODEL_CHOICE = "gpt-4o-mini"  # Options: "ollama", "gpt-4o-mini", "gpt-5-nano"
# ============================================

def get_comedy_model():
    """Get the configured model based on MODEL_CHOICE."""
    
    if MODEL_CHOICE == "ollama":
        from strands.models.ollama import OllamaModel
        
        model = OllamaModel(
            host="http://localhost:32768",
            model_id="llama3.2:3b",
            temperature=0.8,
            max_tokens=200
        )
        print("✅ Using Ollama llama3.2:3b (local)")
        
    elif MODEL_CHOICE == "gpt-4o-mini":
        from strands.models.openai import OpenAIModel
        
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("OPENAI_API_KEY not found in environment variables")
        
        model = OpenAIModel(
            api_key=api_key,
            model_id="gpt-4o-mini",  # Fast and affordable
            temperature=0.8,
            max_tokens=200
        )
        print("✅ Using OpenAI GPT-4o-mini (API)")
        
    elif MODEL_CHOICE == "gpt-5-nano":
        from strands.models.openai import OpenAIModel
        
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("OPENAI_API_KEY not found in environment variables")
        
        model = OpenAIModel(
            api_key=api_key,
            model_id="gpt-5-nano",  # Experimental fast model
            temperature=0.8,
            max_tokens=200
        )
        print("✅ Using OpenAI GPT-5-nano (API)")
        
    else:
        raise ValueError(f"Unknown MODEL_CHOICE: {MODEL_CHOICE}. Options: ollama, gpt-4o-mini, gpt-5-nano")
    
    return model

# Create the model instance
comedy_model = get_comedy_model()