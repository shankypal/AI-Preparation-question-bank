import asyncio, os
from openai import AsyncOpenAI
from ragas.llms import llm_factory
from ragas.metrics.collections import ContextPrecision

async def main():
    async with AsyncOpenAI() as client:
        judge = llm_factory(os.environ["MODEL"], client=client)
        result = await ContextPrecision(llm=judge).ascore(
            user_input="Return period?", reference="30 days",
            retrieved_contexts=["Returns within 30 days.", "Free shipping."])
        print(result.value)

asyncio.run(main())
