"""Deterministic extractive stand-in for the model tier. No learned weights."""
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

class Request(BaseModel):
    evidence: str = Field(max_length=500)

@app.get("/health")
def health():
    return {"ok": True}

@app.post("/generate")
def generate(body: Request):
    return {"answer": body.evidence or "Insufficient evidence."}
