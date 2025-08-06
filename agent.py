retrieval_agent = Agent(model=model_ollama, 
                        system_prompt=system_prompt,
                        tools=[retrieve_from_quadrant])