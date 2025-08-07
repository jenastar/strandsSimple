#!/usr/bin/env python3
"""Test all available tools to ensure they're working."""

from strands import tool
import sys

def test_tool_imports():
    """Test that all tools can be imported."""
    print("Testing tool imports...")
    
    tools_to_test = [
        ("RAG_Tool", ["retrieve_from_qdrant"]),
        ("splunk_tools", ["search_splunk", "send_to_splunk_hec", "query_splunk_fields", "create_splunk_alert"]),
        ("neo4j_tools", ["query_knowledge_graph", "add_to_knowledge_graph", "find_related_knowledge", "update_knowledge_graph_node"]),
        ("strands_tools", ["http_request", "python_repl", "file_read", "file_write", "current_time"])
    ]
    
    all_passed = True
    for module_name, tool_names in tools_to_test:
        try:
            if module_name == "strands_tools":
                # Special handling for strands_tools
                for tool_name in tool_names:
                    exec(f"from {module_name} import {tool_name}")
                print(f"✓ {module_name}: {', '.join(tool_names)}")
            else:
                module = __import__(module_name)
                for tool_name in tool_names:
                    if hasattr(module, tool_name):
                        print(f"✓ {module_name}.{tool_name}")
                    else:
                        print(f"✗ {module_name}.{tool_name} not found")
                        all_passed = False
        except ImportError as e:
            print(f"✗ Failed to import {module_name}: {e}")
            all_passed = False
    
    return all_passed

def test_tool_execution():
    """Test basic tool execution."""
    print("\nTesting tool execution...")
    
    from RAG_Tool import retrieve_from_qdrant
    from splunk_tools import query_splunk_fields
    from neo4j_tools import find_related_knowledge
    
    tests = [
        ("retrieve_from_qdrant", lambda: retrieve_from_qdrant("test query")),
        ("query_splunk_fields", lambda: query_splunk_fields("main")),
        ("find_related_knowledge", lambda: find_related_knowledge("test_node"))
    ]
    
    all_passed = True
    for tool_name, test_func in tests:
        try:
            result = test_func()
            if isinstance(result, dict):
                print(f"✓ {tool_name} returned: {list(result.keys())}")
            else:
                print(f"✓ {tool_name} executed successfully")
        except Exception as e:
            print(f"✗ {tool_name} failed: {e}")
            all_passed = False
    
    return all_passed

def test_agent_creation():
    """Test that agents can be created with tools."""
    print("\nTesting agent creation...")
    
    try:
        from enhanced_agent import enhanced_agent
        print(f"✓ Enhanced agent created successfully")
        return True
    except Exception as e:
        print(f"✗ Failed to create enhanced agent: {e}")
        return False

def main():
    """Run all tests."""
    print("="*50)
    print("Tool Integration Test Suite")
    print("="*50)
    
    results = []
    results.append(("Import Tests", test_tool_imports()))
    results.append(("Execution Tests", test_tool_execution()))
    results.append(("Agent Creation", test_agent_creation()))
    
    print("\n" + "="*50)
    print("Test Summary:")
    print("="*50)
    
    for name, passed in results:
        status = "✓ PASSED" if passed else "✗ FAILED"
        print(f"{name}: {status}")
    
    all_passed = all(r[1] for r in results)
    
    if all_passed:
        print("\n✓ All tests passed! The tool suite is ready.")
        print("\nNext steps:")
        print("1. Pull the Ollama model: docker exec ollama_for_strands_demo ollama pull llama3.2:3b")
        print("2. Create Qdrant collection with Splunk data")
        print("3. Configure Neo4j connection if using knowledge graph")
        print("4. Update Splunk credentials in splunk_tools.py")
    else:
        print("\n✗ Some tests failed. Please check the errors above.")
        sys.exit(1)

if __name__ == "__main__":
    main()