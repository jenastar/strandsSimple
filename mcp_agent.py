"""Agent with MCP (Model Context Protocol) support."""

from strands import Agent
from strands.tools.mcp import MCPClient
from define_models import model_ollama
from RAG_Tool import retrieve_from_qdrant
from splunk_tools import search_splunk, send_to_splunk_hec
import subprocess
from typing import Tuple, Any

def create_mcp_transport() -> Tuple[Any, Any]:
    """Create a transport for MCP server connection.
    
    This example shows how to connect to an MCP server.
    You would replace this with your actual MCP server command.
    """
    # Example: Connect to AWS documentation MCP server
    # return stdio_client(StdioServerParameters(
    #     command="uvx",
    #     args=["awslabs.aws-documentation-mcp-server@latest"]
    # ))
    
    # For now, return None as placeholder
    # In production, you'd return actual transport streams
    raise NotImplementedError("Configure your MCP server connection here")

# System prompt for MCP-enabled agent
mcp_system_prompt = """You are an advanced AI assistant with access to multiple tools and MCP servers.

Your capabilities include:
- Searching vector databases with RAG
- Executing Splunk queries
- Connecting to MCP servers for extended functionality
- Accessing tool documentation and capabilities

Always use the appropriate tools to help users effectively."""

def create_agent_with_mcp():
    """Create an agent with MCP support (when MCP server is available)."""
    try:
        # Create MCP client
        mcp_client = MCPClient(create_mcp_transport)
        
        # Use the MCP client in context manager
        with mcp_client:
            # Get tools from MCP server
            mcp_tools = mcp_client.list_tools_sync()
            
            # Combine MCP tools with local tools
            all_tools = [
                retrieve_from_qdrant,
                search_splunk,
                send_to_splunk_hec,
                *mcp_tools  # Add MCP tools
            ]
            
            # Create agent with combined tools
            agent = Agent(
                model=model_ollama,
                system_prompt=mcp_system_prompt,
                tools=all_tools
            )
            
            return agent, mcp_client
            
    except NotImplementedError:
        print("MCP server not configured. Creating agent with local tools only.")
        return create_agent_without_mcp(), None

def create_agent_without_mcp():
    """Create an agent without MCP (local tools only)."""
    agent = Agent(
        model=model_ollama,
        system_prompt=mcp_system_prompt,
        tools=[
            retrieve_from_qdrant,
            search_splunk,
            send_to_splunk_hec
        ]
    )
    return agent

def demonstrate_tool_access():
    """Demonstrate how to access agent tools."""
    
    # Create agent
    agent = create_agent_without_mcp()
    
    print("Agent Tool Access Examples:")
    print("=" * 50)
    
    # Access tool names (based on SDK documentation)
    if hasattr(agent, 'tool_names'):
        print(f"Available tools: {agent.tool_names}")
    
    # Method-style tool invocation (from documentation)
    # agent.tool.tool_name(param="value")
    if hasattr(agent, 'tool'):
        print("\nTool access available via agent.tool.* interface")
        
        # Example: Call a tool directly
        # result = agent.tool.retrieve_from_qdrant(query="test")
        # print(f"Direct tool call result: {result}")
    
    # Tool registry access (from source code analysis)
    if hasattr(agent, 'tool_registry'):
        print(f"\nTool registry available")
        if hasattr(agent.tool_registry, 'get_tool_names'):
            tool_names = agent.tool_registry.get_tool_names()
            print(f"Registered tools: {tool_names}")
    
    return agent

# Example: Using MCP with specific servers
def connect_to_aws_docs_mcp():
    """Example of connecting to AWS documentation MCP server."""
    try:
        from mcp import stdio_client, StdioServerParameters
        
        # Create MCP client for AWS docs
        aws_docs_client = MCPClient(
            lambda: stdio_client(StdioServerParameters(
                command="uvx",
                args=["awslabs.aws-documentation-mcp-server@latest"]
            ))
        )
        
        # Use within context manager
        with aws_docs_client:
            # Get available tools
            tools = aws_docs_client.list_tools_sync()
            print(f"AWS Docs MCP provides {len(tools)} tools")
            
            # Create agent with MCP tools
            agent = Agent(
                model=model_ollama,
                tools=tools
            )
            
            # Use the agent
            response = agent("Tell me about Amazon Bedrock")
            print(response)
            
    except ImportError:
        print("MCP libraries not fully installed. Install with: pip install mcp")
    except Exception as e:
        print(f"Could not connect to AWS Docs MCP: {e}")

if __name__ == "__main__":
    print("MCP-Enabled Agent Demo")
    print("=" * 50)
    
    # Demonstrate tool access
    agent = demonstrate_tool_access()
    
    print("\n" + "=" * 50)
    print("Agent is ready for queries!")
    print("\nNote: To enable MCP servers:")
    print("1. Install MCP server: npm install -g @modelcontextprotocol/server")
    print("2. Configure your MCP server connection in create_mcp_transport()")
    print("3. Use the agent within the MCP client context manager")