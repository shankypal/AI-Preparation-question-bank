from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field

class Input(BaseModel):
    text: str = Field(min_length=1, max_length=500)

class Output(BaseModel):
    label: str

app = FastAPI()
@app.post("/predict", response_model=Output)
def predict(item: Input):
    label = "billing" if "refund" in item.text.lower() else "review"
    return {"label":label, "internal":"debug"}

with TestClient(app) as c:
    assert c.post("/predict", json={}).status_code == 422
    r = c.post("/predict", json={"text":"refund"})
    print(r.status_code, r.json())
