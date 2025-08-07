from strands import tool
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct
import time
import numpy as np

# Initialize Qdrant client - connecting to local Docker container
# Set check_compatibility=False to skip version check
client = QdrantClient(host="localhost", port=6333, check_compatibility=False)
COLLECTION_NAME = "asksplunk_vectors"

# Placeholder for embedding model - will be replaced with actual model
# For now, we'll create random embeddings of size 384 to match the collection
def get_text_embedding(text: str):
    """Placeholder for text embedding function.
    Replace this with actual embedding model (e.g., sentence-transformers)
    """
    # For testing, return a random 384-dimensional vector
    # This matches the dimension configured in your Qdrant collection
    np.random.seed(hash(text) % 2**32)  # Deterministic based on text
    return np.random.randn(384).tolist()

@tool
def retrieve_from_qdrant(query: str):
    """Retrieves information from the Qdrant vector database based on the given text query.

    Args: 
        query (str): The user query to search in the knowledge base

    Returns:
        dict: Search results including matched documents and scores.
    """
    print(f"Retrieving documents for query: {query}")
    
    # Get embedding for the query
    query_embedding = get_text_embedding(query)
    
    start_time = time.time()
    
    # Do the search
    try:
        query_result = client.search(
            collection_name=COLLECTION_NAME,
            query_vector=query_embedding,
            limit=5
        )
        
        elapsed_time = time.time() - start_time
        print(f"Search completed in {elapsed_time:.3f} seconds")
        
        # Format results
        results = {
            "query": query,
            "num_results": len(query_result),
            "results": []
        }
        
        for point in query_result:
            results["results"].append({
                "id": point.id,
                "score": point.score,
                "payload": point.payload if hasattr(point, 'payload') else {}
            })
        
        return results
        
    except Exception as e:
        print(f"Error querying Qdrant: {e}")
        return {"error": str(e), "query": query}
