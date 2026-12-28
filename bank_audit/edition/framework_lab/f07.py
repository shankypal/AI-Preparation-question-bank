import os
from agents import Agent, Runner, function_tool

@function_tool
def return_days() -> int:
    """Get the public return window."""
    return 30

specialist = Agent(name="Returns", model=os.environ["MODEL"],
                   instructions="Use return_days.", tools=[return_days])
root = Agent(name="FrontDesk", model=os.environ["MODEL"],
             instructions="Transfer returns questions.", handoffs=[specialist])
print(Runner.run_sync(root, "How long for returns?", max_turns=5).final_output)
