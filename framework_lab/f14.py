import os
from strands import Agent, tool
from strands.models import BedrockModel

@tool
def region_for(site: str) -> str:
    """Look up a public site region."""
    return {"HQ":"west"}.get(site, "unknown")

agent = Agent(model=BedrockModel(model_id=os.environ["BEDROCK_MODEL_ID"]),
              tools=[region_for])
print(agent("Which region contains HQ?"))
