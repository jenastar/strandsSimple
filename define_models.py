from strands.models.ollama import OllamaModel

# Create the Ollama model instance using built-in support
model_ollama = OllamaModel(
    host="http://localhost:32768",  # Your Ollama container port
    model_id="llama3.2:3b",         # The model we pulled
    temperature=0.5,
    max_tokens=1000,
    top_p=1
)