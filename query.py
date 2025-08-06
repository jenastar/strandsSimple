#send the query
query_text = "Explain how to use the retrieve_from_quadrant tool"
response = retrieval_agent(query_text)

Markdown(response.message['content'] [0] ['text'])
