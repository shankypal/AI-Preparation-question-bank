"""Real LangChain runtime, scripted chat model, scoped read-only tool. No network."""
from langchain.agents import create_agent
from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.messages import AIMessage, ToolMessage
from langchain_core.outputs import ChatResult, ChatGeneration
from langchain_core.tools import tool
from langgraph.errors import GraphRecursionError


class FixtureModel(BaseChatModel):
    repeat: bool = False
    requested: str = "A17"

    @property
    def _llm_type(self):
        return "offline-fixture"

    def bind_tools(self, tools, **kwargs):
        return self

    def _generate(self, messages, stop=None, run_manager=None, **kwargs):
        if isinstance(messages[-1],ToolMessage) and not self.repeat:
            reply = AIMessage(content="Order status: "+messages[-1].content)
        else:
            reply = AIMessage(content="", tool_calls=[dict(name="status",
                args={"order":self.requested}, id="call-"+str(len(messages)))])
        return ChatResult(generations=[ChatGeneration(message=reply)])


def investigate(scope, requested="A17", repeat=False):
    # Supply scope from the host. Never expose a tenant selector to the model.
    records = {("north","A17"):"shipped", ("south","B9"):"pending"}
    lookups = {}
    @tool
    def status(order: str) -> str:
        """Read the status of one order in the active account."""
        if order not in lookups:
            lookups[order] = records.get((scope,order),"unavailable")
        return lookups[order]

    agent = create_agent(model=FixtureModel(repeat=repeat,requested=requested),
                         tools=[status],system_prompt="Read one order status and report it.")
    try:
        result = agent.invoke({"messages":[{"role":"user","content":"Check my order"}]},
                              config={"recursion_limit":8})
    except GraphRecursionError:
        return {"status":"limit","reads":len(lookups)}
    messages = result["messages"]
    return {"status":"finished","answer":messages[-1].content,"reads":len(lookups),
            "calls":sum(isinstance(m,ToolMessage) for m in messages)}


if __name__ == "__main__":
    for params in ({},{"requested":"B9"},{"repeat":True}):
        print(investigate("north",**params))

