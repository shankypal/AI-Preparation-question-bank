import asyncio
from unittest.mock import AsyncMock

async def consume(ready, close):
    try:
        ready.set()
        await asyncio.Event().wait()
    finally:
        await close()

async def test():
    ready = asyncio.Event()
    close = AsyncMock()
    job = asyncio.create_task(consume(ready,close))
    await asyncio.wait_for(ready.wait(), timeout=2)
    job.cancel()
    try:
        await job
    except asyncio.CancelledError:
        pass
    assert job.cancelled()
    close.assert_awaited_once()
    print("closed once")

if __name__ == "__main__":
    asyncio.run(test())
