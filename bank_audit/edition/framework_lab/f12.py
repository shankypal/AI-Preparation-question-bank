import os
from agno.agent import Agent
from agno.models.openai import OpenAIChat

def warranty(product: str) -> str:
    """Look up public warranty information."""
    return {"A":"12 months"}.get(product, "unknown")

agent = Agent(model=OpenAIChat(id=os.environ["MODEL"]), tools=[warranty])
print(agent.run("Check warranty for A").content)
