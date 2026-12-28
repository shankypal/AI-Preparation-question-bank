"""Single-tenant localhost lab. No user authentication. Do not expose publicly."""
import os
import re
from uuid import uuid4
from contextlib import asynccontextmanager
import httpx
from redis.asyncio import Redis
from redis.exceptions import RedisError
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

DOCS = {"p1":"Refunds require a receipt.", "p2":"Delivery takes three days."}

def retrieve(question):
    terms = set(re.findall(r"[a-z]+", question.lower()))
    hits = [(len(terms.intersection(re.findall(r"[a-z]+", text.lower()))), key)
            for key, text in DOCS.items()]
    score, key = max(hits)
    return key if score else None

@asynccontextmanager
async def lifespan(app):
    async with Redis.from_url(os.getenv("REDIS_URL","redis://redis:6379"),
                              decode_responses=True, socket_timeout=2,
                              socket_connect_timeout=2) as store, httpx.AsyncClient(
            base_url=os.getenv("MODEL_URL","http://model:8000"), timeout=3,
            trust_env=False) as model:
        app.state.store, app.state.model = store, model
        yield

app = FastAPI(lifespan=lifespan)

class Question(BaseModel):
    question: str = Field(min_length=1, max_length=400)

@app.get("/live")
def live():
    return {"live": True}

@app.get("/ready")
def ready():
    return {"ready": bool(DOCS)}

@app.post("/ask")
async def ask(body: Question):
    source = retrieve(body.question)
    try:
        result = await app.state.model.post("/generate", json={"evidence":DOCS.get(source,"")})
        result.raise_for_status()
        return {"source":source, "answer":result.json()["answer"]}
    except (httpx.HTTPError, ValueError, KeyError, TypeError) as exc:
        raise HTTPException(503, "model unavailable") from exc

@app.post("/jobs", status_code=202)
async def enqueue(body: Question):
    job = uuid4().hex
    try:
        await app.state.store.xadd("jobs", {"job":job, "question":body.question})
    except RedisError as exc:
        raise HTTPException(503,"queue unavailable") from exc
    return {"job":job}

@app.get("/jobs/{job}")
async def poll(job: str):
    try:
        result = await app.state.store.get("result:"+job)
    except RedisError as exc:
        raise HTTPException(503,"queue unavailable") from exc
    return {"state":"done","result":result} if result else {"state":"pending-or-unknown"}
