import asyncio
from fastapi import FastAPI, WebSocket
from fastapi.testclient import TestClient
from starlette.websockets import WebSocketDisconnect

app = FastAPI()
@app.websocket("/burst")
async def burst(ws: WebSocket):
    await ws.accept()
    q = asyncio.Queue(maxsize=2)
    try:
        for item in ("A","B","C"):
            q.put_nowait(item)
        while not q.empty():
            async with asyncio.timeout(1):
                await ws.send_text(q.get_nowait())
    except (asyncio.QueueFull, TimeoutError):
        await ws.close(code=1013)
        return
    await ws.close()

with TestClient(app) as c, c.websocket_connect("/burst") as ws:
    try:
        ws.receive_text()
    except WebSocketDisconnect as exc:
        print(exc.code)
