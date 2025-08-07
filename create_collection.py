#!/usr/bin/env python3
"""Create the Qdrant collection for testing."""

from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams

# Connect to Qdrant
client = QdrantClient(host="localhost", port=6333, check_compatibility=False)

# Create collection with 384-dimensional vectors (standard for sentence transformers)
client.create_collection(
    collection_name="asksplunk_vectors",
    vectors_config=VectorParams(size=384, distance=Distance.COSINE),
)

print("✓ Created collection 'asksplunk_vectors' with 384-dimensional vectors")

# Add a test point
from RAG_Tool import get_text_embedding

test_data = [
    {"id": 1, "text": "index=security failed login | stats count by user", "category": "authentication"},
    {"id": 2, "text": "index=web status=404 | timechart span=1h count", "category": "web_monitoring"},
    {"id": 3, "text": "sourcetype=syslog ERROR | dedup host | table host _time message", "category": "error_tracking"}
]

for item in test_data:
    client.upsert(
        collection_name="asksplunk_vectors",
        points=[{
            "id": item["id"],
            "vector": get_text_embedding(item["text"]),
            "payload": {"text": item["text"], "category": item["category"]}
        }]
    )

print(f"✓ Added {len(test_data)} test vectors to collection")

# Verify
info = client.get_collection("asksplunk_vectors")
print(f"✓ Collection has {info.points_count} points")