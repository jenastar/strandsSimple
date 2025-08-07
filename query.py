from agent import retrieval_agent
import json

# Example query to test the system
query_text = "How do I search for failed login attempts in Splunk?"

print(f"Query: {query_text}\n")
print("Sending query to retrieval agent...\n")

# Send the query to the agent
response = retrieval_agent(query_text)

# Process the response
if response:
    # The response structure depends on how strands formats it
    # Let's handle different possible response formats
    
    if hasattr(response, 'message'):
        # If response has a message attribute
        if isinstance(response.message, dict):
            if 'content' in response.message:
                content = response.message['content']
                if isinstance(content, list) and len(content) > 0:
                    # Extract text from content blocks
                    for block in content:
                        if isinstance(block, dict) and 'text' in block:
                            print("Response:", block['text'])
                        elif hasattr(block, 'text'):
                            print("Response:", block.text)
                else:
                    print("Response:", content)
            else:
                print("Response:", json.dumps(response.message, indent=2))
        else:
            print("Response:", response.message)
    elif hasattr(response, 'content'):
        # If response has content attribute directly
        print("Response:", response.content)
    elif isinstance(response, str):
        # If response is a string
        print("Response:", response)
    else:
        # Fallback: print the whole response
        print("Response:", response)
else:
    print("No response received from the agent.")

# Additional example queries you can test
example_queries = [
    "What is the Splunk search command syntax?",
    "How do I create a dashboard in Splunk?",
    "Explain Splunk field extraction",
    "What are Splunk indexes and how do they work?",
    "How to monitor Windows event logs in Splunk?"
]

print("\n" + "="*50)
print("Other example queries you can try:")
for i, query in enumerate(example_queries, 1):
    print(f"{i}. {query}")