import os
from dotenv import load_dotenv
from strands import Agent
import boto3

# Load environment variables from .env file
load_dotenv()

# Check if the environment variable is loaded
bearer_token = os.getenv('AWS_BEARER_TOKEN_BEDROCK')
if bearer_token:
    print("✅ AWS_BEARER_TOKEN_BEDROCK is configured")
    print(f"Token starts with: {bearer_token[:10]}...")
else:
    print("❌ AWS_BEARER_TOKEN_BEDROCK not found")

# Try the newer models that are more likely to work
models_to_try = [
    "anthropic.claude-sonnet-4-20250514-v1:0",  # Latest Sonnet 4
    "anthropic.claude-opus-4-20250514-v1:0",    # Latest Opus 4
    "anthropic.claude-3-7-sonnet-20250219-v1:0", # Latest 3.7 Sonnet
    "anthropic.claude-3-5-sonnet-20241022-v2:0", # 3.5 Sonnet v2
    "anthropic.claude-instant-v1"                 # Claude Instant (usually works)
]

for model_id in models_to_try:
    try:
        print(f"\n🔄 Trying model: {model_id}")
        agent = Agent(model=model_id)
        print("✅ Agent created successfully with Bedrock credentials")
        
        # Test a simple query
        response = agent("Hello! Can you confirm you're working?")
        print("✅ Agent responded successfully")
        print(f"Response: {response.message}")
        break  # Exit if successful
        
    except Exception as e:
        print(f"❌ Error with {model_id}: {e}")
        continue

print("\n If all models fail, try enabling model access in Bedrock console:")
print("1. Go to: https://console.aws.amazon.com/bedrock/")
print("2. Click 'Model access' → 'Anthropic Claude' → 'Manage'")
print("3. Enable the specific models you want to use")