import os
from dotenv import load_dotenv
from strands import Agent
from strands_tools import http_request, python_repl

# Load environment variables
load_dotenv()

#instantiate agent object
hello_agent = Agent(
    tools=[http_request, python_repl],
    model="anthropic.claude-3-haiku-20240307-v1:0",
#    auto_approve=True,
)
#call method on agent object
hello_agent("Tell me how far the ISS is from Portland, Oregon")
