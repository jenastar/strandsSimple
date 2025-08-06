# StrandsSimple - Agentic Systems Demo

A simple demonstration of agentic systems using the Strands framework with AWS Bedrock integration.

## Features
- Agent creation with tool integration (HTTP requests, Python REPL)
- AWS Bedrock model support with multiple model options
- Persistent REPL state for multi-step execution
- ISS tracking example showcasing real-world agent capabilities

## Quick Start
1. Copy `.env.example` to `.env` and configure your AWS credentials
2. Run `uv run python test_credentials.py` to verify setup
3. Execute `uv run python simple.py` for the ISS tracking demo

## Requirements
- Python 3.10+
- AWS Bedrock access with appropriate model permissions
