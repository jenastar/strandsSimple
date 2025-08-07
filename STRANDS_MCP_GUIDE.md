# Strands Agents & MCP Integration Guide

## Overview
This guide documents everything learned about Strands Agents framework and MCP (Model Context Protocol) for porting the askSplunk project to a distributed architecture where each Docker container serves as both a service and an MCP server.

## Key Learnings

### 1. Strands Agents Framework

**Installation:**
```bash
# Basic installation
pip install strands-agents strands-agents-tools

# With Ollama support (IMPORTANT - not documented well)
pip install 'strands-agents[ollama]'

# With MCP support
pip install mcp
```

**Package Structure:**
- `strands` - Core agent framework
- `strands.models` - Model providers (BedrockModel, etc.)
- `strands.models.ollama` - Ollama support (requires [ollama] extra)
- `strands.tools.mcp` - MCP client integration
- `strands_tools` - Built-in tools (http_request, python_repl, etc.)

### 2. Model Configuration

**Ollama Integration (Built-in):**
```python
from strands.models.ollama import OllamaModel

model_ollama = OllamaModel(
    host="http://localhost:11434",  # Ollama server address
    model_id="llama3.2:3b",         # Model to use
    temperature=0.5,
    max_tokens=1000,
    top_p=1
)
```

**Important:** Ollama models must be "pulled" first:
```bash
docker exec <ollama_container> ollama pull llama3.2:3b
```

### 3. Tool Development

**Creating Tools (Direct Python):**
```python
from strands import tool

@tool
def search_splunk(query: str, index: str = "main") -> dict:
    """Tool docstring is used by LLM to understand the tool."""
    # Implementation
    return {"results": data}
```

**Tool Discovery:**
```python
# Access tool names
agent.tool_names  # List of all tool names

# Direct tool invocation
agent.tool.tool_name(param="value")

# Natural language invocation
agent("Use the search tool to find errors")
```

### 4. MCP Architecture

**MCP Server Creation:**
```python
from mcp.server import FastMCP

mcp = FastMCP("Service Name")

@mcp.tool(description="Tool description")
def tool_name(param: str) -> dict:
    """This runs in the MCP server process."""
    return {"result": "data"}

# Run server
if __name__ == "__main__":
    mcp.run()
```

**MCP Client Connection:**
```python
from strands.tools.mcp import MCPClient
from mcp import stdio_client, StdioServerParameters

# Connect to MCP server
mcp_client = MCPClient(
    lambda: stdio_client(StdioServerParameters(
        command="python",
        args=["mcp_server.py"]
    ))
)

# Use with context manager
with mcp_client:
    tools = mcp_client.list_tools_sync()
    agent = Agent(model=model, tools=tools)
```

## askSplunk Architecture with MCP

### Current Architecture (Direct)
```
Agent → Python Tools → Services (Splunk, Qdrant, Neo4j)
```

### Target Architecture (MCP)
```
Central Agent → MCP Clients → MCP Servers (in containers) → Services
```

### Container Design Pattern

Each Docker container should:
1. Run its primary service (Splunk, Qdrant, Neo4j, etc.)
2. Run an MCP server exposing that service's operations
3. Use FastMCP for the server implementation

**Example Dockerfile structure:**
```dockerfile
FROM python:3.10
# Install service dependencies
RUN pip install mcp fastmcp service-client-library

# Copy MCP server code
COPY mcp_server.py /app/

# Run both service and MCP server
CMD ["python", "/app/mcp_server.py"]
```

## Implementation Strategy for askSplunk

### 1. Splunk Container with MCP

**splunk_mcp_server.py:**
```python
from mcp.server import FastMCP
import requests

mcp = FastMCP("Splunk MCP Server")

SPLUNK_HOST = "localhost"
SPLUNK_PORT = 8000
SPLUNK_TOKEN = "your-token"

@mcp.tool(description="Execute Splunk search")
def search_splunk(query: str, earliest: str = "-24h", latest: str = "now") -> dict:
    """Execute SPL query via REST API."""
    # Implementation using Splunk REST API
    response = requests.post(
        f"http://{SPLUNK_HOST}:{SPLUNK_PORT}/services/search/jobs",
        data={"search": query, "earliest_time": earliest, "latest_time": latest},
        headers={"Authorization": f"Splunk {SPLUNK_TOKEN}"}
    )
    return {"job_id": response.json()["sid"]}

@mcp.tool(description="Send events to Splunk HEC")
def send_to_hec(events: list, index: str = "main") -> dict:
    """Send events to HTTP Event Collector."""
    # HEC implementation
    pass

if __name__ == "__main__":
    mcp.run()
```

### 2. Qdrant Container with MCP

**qdrant_mcp_server.py:**
```python
from mcp.server import FastMCP
from qdrant_client import QdrantClient
import numpy as np

mcp = FastMCP("Qdrant MCP Server")
client = QdrantClient(host="localhost", port=6333)

@mcp.tool(description="Search vector database")
def search_vectors(query: str, collection: str = "asksplunk_vectors", limit: int = 5) -> dict:
    """Search for similar vectors."""
    # Generate embedding (placeholder - use actual model)
    query_vector = np.random.randn(384).tolist()
    
    results = client.search(
        collection_name=collection,
        query_vector=query_vector,
        limit=limit
    )
    
    return {
        "results": [
            {"id": r.id, "score": r.score, "payload": r.payload}
            for r in results
        ]
    }

@mcp.tool(description="Add vectors to collection")
def add_vectors(texts: list, collection: str = "asksplunk_vectors") -> dict:
    """Add new vectors to the database."""
    # Implementation
    pass

if __name__ == "__main__":
    mcp.run()
```

### 3. Neo4j Container with MCP

**neo4j_mcp_server.py:**
```python
from mcp.server import FastMCP
from neo4j import GraphDatabase

mcp = FastMCP("Neo4j MCP Server")
driver = GraphDatabase.driver("bolt://localhost:7687", auth=("neo4j", "password"))

@mcp.tool(description="Execute Cypher query")
def query_graph(cypher: str, parameters: dict = None) -> dict:
    """Execute Cypher query on knowledge graph."""
    with driver.session() as session:
        result = session.run(cypher, parameters or {})
        return {"results": [record.data() for record in result]}

@mcp.tool(description="Add knowledge to graph")
def add_knowledge(node_type: str, properties: dict, relationships: list = None) -> dict:
    """Add nodes and relationships to knowledge graph."""
    # Implementation
    pass

if __name__ == "__main__":
    mcp.run()
```

### 4. Central Orchestrator Agent

**main_agent.py:**
```python
from strands import Agent
from strands.models.ollama import OllamaModel
from strands.tools.mcp import MCPClient
from mcp import stdio_client, StdioServerParameters

# Initialize model
model = OllamaModel(
    host="http://ollama:11434",
    model_id="llama3.2:3b"
)

# Connect to all MCP servers
splunk_mcp = MCPClient(
    lambda: stdio_client(StdioServerParameters(
        command="docker",
        args=["exec", "splunk_container", "python", "/app/splunk_mcp_server.py"]
    ))
)

qdrant_mcp = MCPClient(
    lambda: stdio_client(StdioServerParameters(
        command="docker",
        args=["exec", "qdrant_container", "python", "/app/qdrant_mcp_server.py"]
    ))
)

neo4j_mcp = MCPClient(
    lambda: stdio_client(StdioServerParameters(
        command="docker",
        args=["exec", "neo4j_container", "python", "/app/neo4j_mcp_server.py"]
    ))
)

# Create agent with all MCP tools
with splunk_mcp, qdrant_mcp, neo4j_mcp:
    all_tools = (
        splunk_mcp.list_tools_sync() +
        qdrant_mcp.list_tools_sync() +
        neo4j_mcp.list_tools_sync()
    )
    
    agent = Agent(
        model=model,
        tools=all_tools,
        system_prompt="You are an intelligent Splunk assistant with access to vector search and knowledge graphs."
    )
    
    # Use the agent
    response = agent("Find all failed login attempts and check if they match known attack patterns")
```

## Docker Compose Configuration

**docker-compose.yml:**
```yaml
version: '3.8'

services:
  ollama:
    image: ollama/ollama
    ports:
      - "11434:11434"
    volumes:
      - ollama_data:/root/.ollama

  splunk:
    build: ./splunk
    ports:
      - "8000:8000"
      - "8088:8088"  # HEC
      - "9001:9001"  # MCP server
    environment:
      - SPLUNK_START_ARGS=--accept-license
      - SPLUNK_PASSWORD=Password1
    volumes:
      - ./splunk/mcp_server.py:/app/mcp_server.py

  qdrant:
    build: ./qdrant
    ports:
      - "6333:6333"
      - "9002:9002"  # MCP server
    volumes:
      - qdrant_data:/qdrant/storage
      - ./qdrant/mcp_server.py:/app/mcp_server.py

  neo4j:
    build: ./neo4j
    ports:
      - "7474:7474"  # Web UI
      - "7687:7687"  # Bolt
      - "9003:9003"  # MCP server
    environment:
      - NEO4J_AUTH=neo4j/password
    volumes:
      - neo4j_data:/data
      - ./neo4j/mcp_server.py:/app/mcp_server.py

  orchestrator:
    build: ./orchestrator
    depends_on:
      - ollama
      - splunk
      - qdrant
      - neo4j
    volumes:
      - ./orchestrator:/app
    command: python /app/main_agent.py

volumes:
  ollama_data:
  qdrant_data:
  neo4j_data:
```

## Key Considerations

### 1. MCP Communication Methods

**stdio (Standard I/O):**
- Best for subprocess communication
- Used when MCP server runs as subprocess

**HTTP Transport:**
- Better for container-to-container communication
- Requires HTTP server wrapper for MCP

**Example HTTP MCP Server:**
```python
from fastapi import FastAPI
from mcp.server import FastMCP
import uvicorn

app = FastAPI()
mcp = FastMCP("Service Name")

@mcp.tool(description="Tool description")
def tool_function(param: str) -> dict:
    return {"result": "data"}

# Mount MCP to FastAPI
app.mount("/mcp", mcp.get_asgi_app())

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=9001)
```

### 2. Tool Organization

**Service-Specific Tools:**
- Each container exposes only its service's operations
- Clear separation of concerns
- Easy to scale individual services

**Shared Tools:**
- Common utilities can be in orchestrator
- Or create a dedicated "tools" MCP server

### 3. Error Handling

```python
@mcp.tool(description="Safe tool with error handling")
def safe_tool(param: str) -> dict:
    try:
        # Tool logic
        return {"success": True, "data": result}
    except Exception as e:
        return {"success": False, "error": str(e)}
```

### 4. Authentication & Security

- Use environment variables for credentials
- Implement token validation in MCP servers
- Consider TLS for production MCP communication

## Testing Strategy

### 1. Test Individual MCP Servers
```bash
# Test Splunk MCP
docker exec splunk_container python -c "
from mcp_server import mcp
tools = mcp.list_tools()
print(f'Splunk MCP provides {len(tools)} tools')
"
```

### 2. Test MCP Connectivity
```python
# test_mcp_connection.py
from strands.tools.mcp import MCPClient
from mcp import stdio_client, StdioServerParameters

client = MCPClient(
    lambda: stdio_client(StdioServerParameters(
        command="docker",
        args=["exec", "splunk_container", "python", "/app/mcp_server.py"]
    ))
)

with client:
    tools = client.list_tools_sync()
    print(f"Connected! Found {len(tools)} tools")
```

### 3. End-to-End Test
```python
# Full workflow test
agent("Search Splunk for errors, find similar patterns in vector DB, and update knowledge graph")
```

## Migration Checklist

- [ ] Create MCP server for Splunk container
- [ ] Create MCP server for Qdrant container
- [ ] Create MCP server for Neo4j container
- [ ] Update Dockerfiles to run MCP servers
- [ ] Create orchestrator agent with MCP clients
- [ ] Update docker-compose.yml with MCP ports
- [ ] Test individual MCP servers
- [ ] Test MCP client connections
- [ ] Test end-to-end workflows
- [ ] Implement error handling and retry logic
- [ ] Add authentication to MCP servers
- [ ] Document MCP tool APIs

## Troubleshooting

### Common Issues

1. **"MCP server not responding"**
   - Check if MCP server is running in container
   - Verify port mappings in docker-compose
   - Check firewall/network settings

2. **"Tool not found"**
   - Ensure MCP server is started before client connects
   - Check tool registration with `mcp.list_tools()`
   - Verify tool names match exactly

3. **"Context manager error"**
   - Always use MCP clients within `with` statement
   - Don't store references to tools outside context

4. **"Ollama model not found"**
   - Run `docker exec ollama_container ollama pull model_name`
   - Verify model name matches exactly
   - Check Ollama container is running

## Resources

- **Strands Documentation**: https://strandsagents.com
- **MCP Specification**: https://modelcontextprotocol.io
- **Strands GitHub**: https://github.com/strands-agents
- **MCP Servers Examples**: https://github.com/modelcontextprotocol/servers

## Summary

The key insight is that MCP allows complete service isolation while maintaining a unified agent interface. Each Docker container becomes both a service provider AND an MCP tool server, creating a clean, scalable architecture for the askSplunk project.

**Direct Python Tools** (current): Simple, fast, but tightly coupled
**MCP Architecture** (target): Distributed, scalable, language-agnostic

The migration involves:
1. Creating MCP servers for each service
2. Updating containers to run MCP servers
3. Creating an orchestrator agent that connects to all MCP servers
4. Testing the distributed system

This architecture allows you to:
- Scale services independently
- Use different languages for different services
- Share tools across multiple agents
- Maintain clean service boundaries