import os
from google.adk.agents import LlmAgent, SequentialAgent

model = os.environ["MODEL"]
draft = LlmAgent(name="Draft", model=model, instruction="Summarize the request.",
                 output_key="draft")
review = LlmAgent(name="Review", model=model, instruction="Review this draft: {draft}")
root_agent = SequentialAgent(name="Editorial", sub_agents=[draft, review])
print([a.name for a in root_agent.sub_agents])
