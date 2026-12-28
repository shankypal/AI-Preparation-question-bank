import os
from typing import Literal
from pydantic import BaseModel
from pydantic_ai import Agent, RunContext

class Finding(BaseModel):
    status: Literal["sent","unknown"]

agent = Agent(os.environ["MODEL"], deps_type=dict, output_type=Finding, retries=1)

@agent.tool
def lookup(ctx: RunContext[dict], order: str) -> str:
    """Read an order in this request's scope."""
    return ctx.deps.get(order, "unknown")

print(agent.run_sync("Look up A", deps={"A":"sent"}).output)
