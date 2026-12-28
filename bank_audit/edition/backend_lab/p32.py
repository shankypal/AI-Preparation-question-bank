import asyncio
from fastapi import FastAPI, WebSocket
from fastapi.testclient import TestClient
from starlette.websockets import WebSocketDisconnect

app = FastAPI()

async def pump(send):
    q = asyncio.Queue(maxsize=2)
    async def consume():
        while True:
            item = await q.get()
            try:
                async with asyncio.timeout(1):
                    await send(item)
            finally:
                q.task_done()
    consumer = asyncio.create_task(consume())
    try:
        for item in ("A","B","C","D"):
            q.put_nowait(item)
            await asyncio.sleep(0)
        async with asyncio.timeout(2):
            await q.join()
        return 1000
    except (asyncio.QueueFull, TimeoutError):
        return 1013
    finally:
        consumer.cancel()
        await asyncio.gather(consumer, return_exceptions=True)

@app.websocket("/burst")
async def burst(ws: WebSocket):
    await ws.accept()
    code = await pump(ws.send_text)
    await ws.close(code=code)

async def controlled():
    seen = []
    async def fast(x):
        seen.append(x)
    async def blocked(x):
        await asyncio.Event().wait()
    assert await pump(fast) == 1000 and seen == list("ABCD")
    assert await pump(blocked) == 1013

if __name__ == "__main__":
    asyncio.run(controlled())
    with TestClient(app) as client, client.websocket_connect("/burst") as ws:
        try:
            received = []
            while True:
                received.append(ws.receive_text())
        except WebSocketDisconnect as exc:
            assert exc.code in (1000, 1013)
            if exc.code == 1000:
                assert received == list("ABCD")
    print(1013)
