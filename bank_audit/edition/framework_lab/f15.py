import os
from smolagents import InferenceClientModel, ToolCallingAgent, tool

@tool
def lookup(code: str) -> str:
    """Find a public product.
    Args:
        code: Catalog identifier.
    """
    return {"A":"Cable"}.get(code, "unknown")

model = InferenceClientModel(model_id=os.environ["HF_MODEL"])
print(ToolCallingAgent(model=model, tools=[lookup], max_steps=3).run("Look up A"))
