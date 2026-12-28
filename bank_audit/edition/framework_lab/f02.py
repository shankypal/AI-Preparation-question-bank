from typing import TypedDict
from langgraph.graph import START, END, StateGraph
from langgraph.checkpoint.memory import InMemorySaver

class State(TypedDict):
    amount: int
    review: bool

g = StateGraph(State)
g.add_node("check", lambda s: {"review": s["amount"] > 500})
g.add_edge(START, "check")
g.add_edge("check", END)
app = g.compile(checkpointer=InMemorySaver())
print(app.invoke({"amount": 600, "review": False},
                 {"configurable": {"thread_id":"demo"}})["review"])
