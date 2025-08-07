"""Enhanced agent with Splunk, Neo4j, and Qdrant integration."""

from strands import Agent
from strands_tools import http_request, python_repl, file_read, file_write, current_time
from define_models import model_ollama
from RAG_Tool import retrieve_from_qdrant
from splunk_tools import search_splunk, send_to_splunk_hec, query_splunk_fields, create_splunk_alert
from neo4j_tools import query_knowledge_graph, add_to_knowledge_graph, find_related_knowledge, update_knowledge_graph_node

# Enhanced system prompt that explains all available capabilities
system_prompt = """You are an advanced security analyst assistant with access to multiple data sources and tools:

## Available Data Sources:
1. **Qdrant Vector Database**: Contains Splunk documentation and query examples
   - Use `retrieve_from_qdrant` to search for relevant information

2. **Neo4j Knowledge Graph**: Stores relationships between security events, queries, and patterns
   - Use knowledge graph tools to explore connections

3. **Splunk**: Security information and event management platform
   - Use Splunk tools to search logs and create alerts

## Your Capabilities:
- Search vector database for similar queries and documentation
- Query and update the knowledge graph to track relationships
- Execute Splunk searches and analyze security events
- Create alerts and send events to Splunk
- Perform calculations and execute Python code
- Make HTTP requests to external services
- Read and write files for persistence

## Workflow:
1. When asked about Splunk queries, first search the vector database
2. Check the knowledge graph for related patterns or previous incidents
3. Suggest and help execute appropriate Splunk searches
4. Store useful patterns back to the knowledge graph
5. Create alerts for ongoing monitoring when appropriate

Always provide comprehensive answers with practical examples."""

# Create the enhanced agent with all tools
enhanced_agent = Agent(
    model=model_ollama,
    system_prompt=system_prompt,
    tools=[
        # RAG tool
        retrieve_from_qdrant,
        
        # Splunk tools
        search_splunk,
        send_to_splunk_hec,
        query_splunk_fields,
        create_splunk_alert,
        
        # Neo4j tools
        query_knowledge_graph,
        add_to_knowledge_graph,
        find_related_knowledge,
        update_knowledge_graph_node,
        
        # Utility tools from strands_tools
        http_request,
        python_repl,
        file_read,
        file_write,
        current_time
    ]
)

# Example usage
if __name__ == "__main__":
    print("Enhanced Agent with Full Tool Suite")
    print("=" * 50)
    
    # Show available tools using the proper API
    if hasattr(enhanced_agent, 'tool_names'):
        print(f"Available tools: {enhanced_agent.tool_names}")
    elif hasattr(enhanced_agent, 'tool_registry'):
        # Alternative way to access tools via registry
        if hasattr(enhanced_agent.tool_registry, 'get_tool_names'):
            print(f"Available tools: {enhanced_agent.tool_registry.get_tool_names()}")
    
    print("\nAgent created successfully!")
    print("\nTool invocation examples:")
    print("  - Natural language: enhanced_agent('Search for Splunk queries')")
    print("  - Method style: enhanced_agent.tool.retrieve_from_qdrant(query='test')")
    print("\nReady for queries!")