from strands import Agent, tool

@tool
def retrieve_from_quadrant(query: str):
 """Retrieves information from the Quadrant vector database based on the given text query.

 Args: 
    query (str): The user query to search in the knowledge base

 Returns:
    list: List of paths to the matched documents.
 """
global client, COLLECTION_NAME, colpali_processor, colpali_model

print(f"Retrieving documents for query: {query}")

with torch.no_grad():
    text_embedding = colpali_processor(query)
    text_embedding = colpali_model(**text_embedding)

token_query = text_embedding.[0].cpu().float().numpy().tolist()
start_time = time.time()

#do the search
query_result = client.query_points(
   collection_name=COLLECTION_NAME,
   query=token_query,
   limit=5

)
