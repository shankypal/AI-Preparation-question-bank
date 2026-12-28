from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.testclient import TestClient

app = FastAPI()
@app.websocket("/events")
async def events(ws: WebSocket):
    await ws.accept()
    seq = 0
    try:
        while True:
            text = await ws.receive_text()
            seq += 1
            await ws.send_json({"seq":seq, "length":len(text)})
    except WebSocketDisconnect:
        return

with TestClient(app) as c, c.websocket_connect("/events") as ws:
    ids = []
    for msg in ("red","blue"):
        ws.send_text(msg)
        ids.append(ws.receive_json()["seq"])
    print(ids)
