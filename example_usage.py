#!/usr/bin/env python3
"""Example usage of strands agents with tools and MCP."""

from enhanced_agent import enhanced_agent
from mcp_agent import demonstrate_tool_access
import json

def example_direct_tool_call():
    """Example of calling tools directly via the agent."""
    print("\n" + "="*50)
    print("Example: Direct Tool Invocation")
    print("="*50)
    
    # Method 1: Using agent.tool.* interface
    if hasattr(enhanced_agent, 'tool'):
        try:
            # Call RAG tool directly
            result = enhanced_agent.tool.retrieve_from_qdrant(query="Splunk search syntax")
            print(f"RAG search result: {json.dumps(result, indent=2)}")
        except Exception as e:
            print(f"Direct tool call example (would work with data): {e}")
    
    # Method 2: Natural language invocation
    print("\nNatural language tool use:")
    print("enhanced_agent('Search the database for Splunk alert examples')")
    print("This would trigger the retrieve_from_qdrant tool automatically")

def example_tool_introspection():
    """Example of examining available tools."""
    print("\n" + "="*50)
    print("Example: Tool Introspection")
    print("="*50)
    
    # Get all tool names
    if hasattr(enhanced_agent, 'tool_names'):
        tools = enhanced_agent.tool_names
        print(f"Total tools available: {len(tools)}")
        
        # Categorize tools
        rag_tools = [t for t in tools if 'qdrant' in t.lower()]
        splunk_tools = [t for t in tools if 'splunk' in t.lower()]
        neo4j_tools = [t for t in tools if 'knowledge_graph' in t.lower()]
        utility_tools = [t for t in tools if t in ['http_request', 'python_repl', 'file_read', 'file_write', 'current_time']]
        
        print(f"\nRAG Tools: {rag_tools}")
        print(f"Splunk Tools: {splunk_tools}")
        print(f"Neo4j Tools: {neo4j_tools}")
        print(f"Utility Tools: {utility_tools}")

def example_workflow():
    """Example of a complete workflow using multiple tools."""
    print("\n" + "="*50)
    print("Example: Multi-Tool Workflow")
    print("="*50)
    
    workflow = """
    Example workflow that the agent could execute:
    
    1. User asks: "Find security events related to failed logins"
    
    2. Agent workflow:
       a) retrieve_from_qdrant("failed login Splunk query")
          → Gets relevant Splunk query patterns from vector DB
       
       b) search_splunk("index=security action=failed_login | stats count by user")
          → Executes the Splunk search
       
       c) add_to_knowledge_graph({
            "type": "SecurityPattern",
            "query": "failed_login_search",
            "timestamp": current_time()
          })
          → Stores the pattern in knowledge graph
       
       d) create_splunk_alert("Failed Login Monitor", search_query, "*/15 * * * *")
          → Creates an alert for ongoing monitoring
    
    3. Agent returns comprehensive results with:
       - Historical patterns from vector DB
       - Current event data from Splunk
       - Relationship context from knowledge graph
       - Proactive monitoring setup
    """
    print(workflow)

def example_mcp_usage():
    """Example of MCP integration patterns."""
    print("\n" + "="*50)
    print("Example: MCP Integration Patterns")
    print("="*50)
    
    mcp_example = """
    MCP (Model Context Protocol) enables connecting to external tool servers:
    
    1. AWS Documentation Server:
       from strands.tools.mcp import MCPClient
       from mcp import stdio_client, StdioServerParameters
       
       aws_client = MCPClient(
           lambda: stdio_client(StdioServerParameters(
               command="uvx",
               args=["awslabs.aws-documentation-mcp-server@latest"]
           ))
       )
       
       with aws_client:
           tools = aws_client.list_tools_sync()
           agent = Agent(model=model_ollama, tools=tools)
           response = agent("How do I use Bedrock with Python?")
    
    2. Custom MCP Server:
       - Create server with FastMCP
       - Define tools with @mcp.tool decorator
       - Connect via stdio or HTTP transport
    
    3. Benefits:
       - Dynamic tool discovery
       - Standardized tool interface
       - Hot-reloading capabilities
       - Cross-platform compatibility
    """
    print(mcp_example)

def main():
    """Run all examples."""
    print("="*50)
    print("Strands Agents: Tools and MCP Examples")
    print("="*50)
    
    # Show basic agent info
    print(f"\nAgent configured with {len(enhanced_agent.tool_names)} tools")
    
    # Run examples
    example_tool_introspection()
    example_direct_tool_call()
    example_workflow()
    example_mcp_usage()
    
    print("\n" + "="*50)
    print("Summary")
    print("="*50)
    print("""
    The agent is ready to:
    1. Search vector databases (Qdrant)
    2. Execute Splunk queries and create alerts
    3. Manage knowledge graphs (Neo4j)
    4. Connect to MCP servers for extended capabilities
    5. Use utility tools (HTTP, Python, files, time)
    
    Next steps:
    - Pull Ollama model: docker exec ollama_for_strands_demo ollama pull llama3.2:3b
    - Populate Qdrant with data
    - Configure actual service connections
    - Set up MCP servers for additional capabilities
    """)

if __name__ == "__main__":
    main()