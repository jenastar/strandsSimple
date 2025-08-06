import os
from dotenv import load_dotenv
from strands import Agent
from strands_tools import http_request, python_repl

# Load environment variables
load_dotenv()

# Set the STRANDS_API_KEY from AWS_BEARER_TOKEN_BEDROCK
os.environ['STRANDS_API_KEY'] = os.getenv('AWS_BEARER_TOKEN_BEDROCK')

#instantiate agent object
# Try with Claude Haiku which might have access
hello_agent = Agent(
    tools=[http_request, python_repl],
    model="anthropic.claude-3-haiku-20240307-v1:0"
)
#call method on agent object
hello_agent("figure out where the ISS is relative to Portland, Oregon")