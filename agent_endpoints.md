# Strands Agent Endpoints and Methods

## Core Agent Methods

### Synchronous Methods

#### `__call__(prompt, **kwargs) -> AgentResult`
- Primary method to invoke an agent
- Takes a prompt string or list of ContentBlocks
- Returns an AgentResult object
- Example: `result = agent("Do something")`

### Asynchronous Methods  

#### `invoke_async(prompt, **kwargs) -> AgentResult`
- Async version of agent invocation
- Same parameters as `__call__`
- Returns AgentResult asynchronously
- Example: `result = await agent.invoke_async("Do something")`

#### `stream_async(prompt, **kwargs) -> AsyncIterator`
- Streams agent responses asynchronously
- Returns an async iterator of events
- Useful for real-time streaming applications
- Example: `async for event in agent.stream_async("Do something"): ...`

### Structured Output Methods

#### `structured_output(prompt, schema) -> Structured Response`
- Returns structured data matching a provided schema
- Useful for getting JSON/typed responses

#### `structured_output_async(prompt, schema) -> Structured Response`
- Async version of structured output

## Agent Properties

### `tool_names`
- List of tool names available to the agent
- Read-only property

### `tools`
- List of tool objects registered with the agent
- Set during initialization: `Agent(tools=[...])`

## Agent Initialization

```python
Agent(
    model=...,           # Model configuration
    tools=[...],         # List of tools
    system_prompt="...", # System instructions
    **kwargs
)
```

## Return Types

### `AgentResult`
- Primary return type from agent calls
- Contains the agent's response
- Access message via string conversion: `str(result)`
- Internal structure includes message content and metadata

## Tool Integration

### `@tool` decorator
- Decorates functions to make them available as agent tools
- Example:
```python
@tool
def my_tool(param: str) -> str:
    """Tool description"""
    return result
```

### `ToolCaller`
- Internal class for managing tool execution
- Handles tool dispatch and result processing

## Streaming Support

- Enable via model configuration: `streaming=True`
- Use `stream_async()` for async streaming
- Returns events that can be processed in real-time

## Model Agnostic

Supports multiple providers:
- OpenAI
- Anthropic  
- Ollama (local)
- Amazon Bedrock
- LlamaAPI
- Custom providers via LiteLLM

## Usage Patterns

### Simple Call
```python
agent = Agent(model=..., tools=[...])
result = agent("Do task")
print(result)  # Prints agent response
```

### With Tools
```python
@tool
def get_weather(city: str) -> str:
    return f"Weather in {city}"

agent = Agent(model=..., tools=[get_weather])
result = agent("What's the weather in NYC?")
```

### Async Pattern
```python
async def main():
    agent = Agent(model=..., tools=[...])
    result = await agent.invoke_async("Do task")
    print(result)
```

## HTTP/REST Endpoints

Strands agents don't expose HTTP endpoints directly. They are Python objects meant to be integrated into your application. To expose as HTTP:

1. Wrap in Flask/FastAPI
2. Create custom endpoints that call agent methods
3. Handle streaming via Server-Sent Events (SSE) or WebSockets

Example web integration:
```python
from flask import Flask, jsonify
app = Flask(__name__)

agent = Agent(...)

@app.route('/agent/invoke', methods=['POST'])
def invoke_agent():
    prompt = request.json['prompt']
    result = agent(prompt)
    return jsonify({'response': str(result)})
```

## Key Points

- Agents are Python objects, not HTTP services
- Primary interface is `__call__` method
- Supports sync and async patterns
- Tools extend agent capabilities
- Model-agnostic design
- No built-in HTTP server - integrate with web frameworks as needed