"""Example of actually using MCP with strands agents."""

from strands import Agent
from strands.tools.mcp import MCPClient
from mcp import stdio_client, StdioServerParameters
from define_models import model_ollama

# Example 1: Connect to an actual MCP server (if one was running)
def use_real_mcp_server():
    """This would connect to a real MCP server if we had one running."""
    
    # For example, AWS Documentation MCP server:
    aws_docs_client = MCPClient(
        lambda: stdio_client(StdioServerParameters(
            command="uvx",  # or "npx" for npm-based servers
            args=["awslabs.aws-documentation-mcp-server@latest"]
        ))
    )
    
    # Must use within context manager
    with aws_docs_client:
        # Get tools from the MCP server
        mcp_tools = aws_docs_client.list_tools_sync()
        print(f"MCP server provides {len(mcp_tools)} tools")
        
        # Create agent with MCP tools
        agent = Agent(
            model=model_ollama,
            tools=mcp_tools  # These are MCP protocol tools, not Python functions
        )
        
        # Use the agent - tools are called via MCP protocol
        response = agent("How do I use Amazon Bedrock?")
        print(response)

# Example 2: Create our own MCP server for Qdrant
def create_qdrant_mcp_server():
    """This would create an MCP server exposing Qdrant operations."""
    
    # We'd need to create a separate server process using FastMCP:
    example_server_code = '''
    # qdrant_mcp_server.py (separate file/process)
    from mcp.server import FastMCP
    from qdrant_client import QdrantClient
    
    mcp = FastMCP("Qdrant MCP Server")
    client = QdrantClient(host="localhost", port=6333)
    
    @mcp.tool(description="Search Qdrant vector database")
    def search_vectors(query: str, collection: str = "asksplunk_vectors") -> dict:
        """Search vectors via MCP protocol."""
        # This runs in the MCP server process
        results = client.search(collection, query_vector=embed(query), limit=5)
        return {"results": results}
    
    # Run with: python qdrant_mcp_server.py
    '''
    
    print("To use MCP, you'd create a server like this:")
    print(example_server_code)
    
    # Then connect to it:
    print("\nThen connect from your agent:")
    print("""
    qdrant_mcp = MCPClient(
        lambda: stdio_client(StdioServerParameters(
            command="python",
            args=["qdrant_mcp_server.py"]
        ))
    )
    
    with qdrant_mcp:
        tools = qdrant_mcp.list_tools_sync()
        agent = Agent(model=model_ollama, tools=tools)
    """)

# Example 3: What we're actually doing (NOT MCP)
def our_current_approach():
    """What we're actually using - direct Python tools, not MCP."""
    
    from RAG_Tool import retrieve_from_qdrant
    from enhanced_agent import enhanced_agent
    
    print("Our current setup (NOT using MCP):")
    print("1. Tools are Python functions with @tool decorator")
    print("2. They run in the same process as the agent")
    print("3. Direct Python connections to services")
    
    # This is a direct Python function call, not MCP
    result = enhanced_agent.tool.retrieve_from_qdrant(query="test")
    print(f"\nDirect tool call result: {type(result)}")
    
    print("\nAdvantages of our approach:")
    print("- Simpler setup (no separate servers)")
    print("- Faster (no inter-process communication)")
    print("- Easier debugging")
    
    print("\nWhen you'd want MCP:")
    print("- Tools in different languages")
    print("- Shared tool servers across multiple agents")
    print("- Isolation/sandboxing requirements")
    print("- Standardized tool distribution")

if __name__ == "__main__":
    print("="*60)
    print("MCP vs Direct Tools Comparison")
    print("="*60)
    
    our_current_approach()
    
    print("\n" + "="*60)
    print("MCP would require:")
    print("="*60)
    create_qdrant_mcp_server()
    
    print("\n" + "="*60)
    print("Summary:")
    print("="*60)
    print("We have MCP support available but aren't using it.")
    print("Our tools are direct Python functions, which is simpler and faster.")
    print("MCP is for when you need tool servers running separately.")