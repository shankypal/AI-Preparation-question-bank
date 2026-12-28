import os
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_openai import ChatOpenAI

@tool
def status(order: str) -> str:
    """Read a demo order status."""
    return {"A": "shipped"}.get(order, "unknown")

app = create_agent(ChatOpenAI(model=os.environ["MODEL"]), tools=[status])
result = app.invoke({"messages": [{"role":"user","content":"Check order A"}]},
                    config={"recursion_limit": 8})
print(result["messages"][-1].content)
