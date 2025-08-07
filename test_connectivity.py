#!/usr/bin/env python3
"""Test connectivity to Ollama and Qdrant services."""

import sys
import requests
import ollama
from qdrant_client import QdrantClient

def test_ollama():
    """Test Ollama connectivity."""
    print("Testing Ollama connectivity...")
    try:
        # Test API endpoint
        response = requests.get("http://localhost:32768/api/tags")
        response.raise_for_status()
        
        # Test with ollama client
        client = ollama.Client(host="http://localhost:32768")
        models = client.list()
        
        print("✓ Ollama is accessible")
        if 'models' in models and isinstance(models['models'], list):
            print(f"  Available models: {[m.get('name', m.get('model', 'unknown')) for m in models['models']]}")
        else:
            print(f"  Response: {models}")
        return True
    except Exception as e:
        print(f"✗ Ollama connection failed: {e}")
        return False

def test_qdrant():
    """Test Qdrant connectivity."""
    print("\nTesting Qdrant connectivity...")
    try:
        # Connect to Qdrant
        client = QdrantClient(host="localhost", port=6333, check_compatibility=False)
        
        # Get collections
        collections = client.get_collections()
        
        print("✓ Qdrant is accessible")
        print(f"  Collections: {[c.name for c in collections.collections]}")
        
        # Check the asksplunk_vectors collection
        if any(c.name == "asksplunk_vectors" for c in collections.collections):
            info = client.get_collection("asksplunk_vectors")
            print(f"  asksplunk_vectors info:")
            print(f"    - Vector size: {info.config.params.vectors.size}")
            print(f"    - Distance metric: {info.config.params.vectors.distance}")
            print(f"    - Points count: {info.points_count}")
        
        return True
    except Exception as e:
        print(f"✗ Qdrant connection failed: {e}")
        return False

def test_rag_tool():
    """Test the RAG tool function."""
    print("\nTesting RAG tool...")
    try:
        from RAG_Tool import retrieve_from_qdrant
        
        # Test with a sample query
        result = retrieve_from_qdrant("test query")
        
        print("✓ RAG tool is working")
        print(f"  Result structure: {list(result.keys()) if isinstance(result, dict) else type(result)}")
        
        if isinstance(result, dict) and 'error' not in result:
            print(f"  Number of results: {result.get('num_results', 0)}")
        
        return True
    except Exception as e:
        print(f"✗ RAG tool failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Run all connectivity tests."""
    print("="*50)
    print("Connectivity Test Suite")
    print("="*50)
    
    results = []
    results.append(("Ollama", test_ollama()))
    results.append(("Qdrant", test_qdrant()))
    results.append(("RAG Tool", test_rag_tool()))
    
    print("\n" + "="*50)
    print("Test Summary:")
    print("="*50)
    
    for name, passed in results:
        status = "✓ PASSED" if passed else "✗ FAILED"
        print(f"{name}: {status}")
    
    all_passed = all(r[1] for r in results)
    
    if all_passed:
        print("\n✓ All tests passed! The system is ready to use.")
    else:
        print("\n✗ Some tests failed. Please check the services and try again.")
        sys.exit(1)

if __name__ == "__main__":
    main()