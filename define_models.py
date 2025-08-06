from strands.sdk.models import BedrockModel, OllamaModel
from strands_tools import 

#define ollama model
model_ollama = OllamaModel(
    model_id="llama3.2:latest",
    base_url="http://host.docker.internal:11434",
    temperature=0.5,
    max_tokens=1000,
    top_p=1,
    frequency_penalty=0,
    presence_penalty=0,
)