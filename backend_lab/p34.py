import json
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from fastapi.testclient import TestClient

app = FastAPI()
def frames():
    for i, delta in enumerate(["line\nbreak","ok"], 1):
        data = json.dumps({"delta":delta})
        yield f"id: {i}\ndata: {data}\n\n"

@app.get("/stream")
def stream():
    return StreamingResponse(frames(), media_type="text/event-stream")

with TestClient(app) as c:
    body = c.get("/stream").text
    events = body.strip().split("\n\n")
    print(len(events), "\\n" in events[0])
