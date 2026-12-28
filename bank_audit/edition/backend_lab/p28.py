from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from fastapi.testclient import TestClient

@asynccontextmanager
async def lifespan(app):
    app.state.model = {"version":"v1"}
    try:
        yield
    finally:
        app.state.model = None

app = FastAPI(lifespan=lifespan)
@app.get("/version")
async def version(request: Request):
    return request.app.state.model["version"]

with TestClient(app) as client:
    versions = [client.get("/version").json() for _ in range(2)]
assert app.state.model is None
print(*versions, "closed")
