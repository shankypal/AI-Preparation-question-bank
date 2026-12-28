import asyncio, os
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.conditions import MaxMessageTermination
from autogen_ext.models.openai import OpenAIChatCompletionClient

async def main():
    client = OpenAIChatCompletionClient(model=os.environ["MODEL"])
    try:
        team = RoundRobinGroupChat([
            AssistantAgent("writer", model_client=client),
            AssistantAgent("critic", model_client=client, system_message="Check factual accuracy.")
        ], termination_condition=MaxMessageTermination(3))
        print((await team.run(task="Summarize: window is 30 days")).stop_reason)
    finally:
        await client.close()

if __name__ == "__main__":
    asyncio.run(main())
