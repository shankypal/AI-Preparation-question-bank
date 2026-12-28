from threading import Lock
from fastapi import FastAPI, Header, HTTPException, Response
from fastapi.testclient import TestClient
from pydantic import BaseModel

class Body(BaseModel):
    value: str

app = FastAPI()
lock = Lock()
state = {"version":1, "value":"old"}

@app.put("/prompt")
def update(body: Body, response: Response, if_match: str | None = Header(None)):
    with lock:
        if if_match is None:
            raise HTTPException(428)
        if if_match != f'"{state["version"]}"':
            raise HTTPException(412)
        state.update(value=body.value, version=state["version"]+1)
        response.headers["ETag"] = f'"{state["version"]}"'
        return dict(state)

with TestClient(app) as c:
    headers = {"If-Match":'"1"'}
    codes = [c.put("/prompt",headers=headers,json={"value":v}).status_code
             for v in ["first","second"]]
    print(*codes)
