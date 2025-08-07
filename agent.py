from strands import Agent
from define_models import model_ollama
from RAG_Tool import retrieve_from_qdrant

# Define a system prompt for the retrieval agent
system_prompt = """You are a helpful assistant with access to a Qdrant vector database containing Splunk knowledge.
You can use the retrieve_from_qdrant tool to search for relevant information based on user queries.

When a user asks a question:
1. Use the retrieve_from_qdrant tool to search for relevant information
2. Analyze the retrieved results
3. Provide a comprehensive answer based on the retrieved context

If no relevant information is found, let the user know and provide general guidance if possible."""

# Create the retrieval agent with Ollama model and Qdrant tool
retrieval_agent = Agent(
    model=model_ollama,
    system_prompt=system_prompt,
    tools=[retrieve_from_qdrant]
)