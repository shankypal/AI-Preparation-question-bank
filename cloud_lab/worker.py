"""Bounded, read-only agent with deterministic policy and Redis Streams recovery."""
import os
from socket import gethostname
from redis import Redis
from redis.exceptions import ResponseError
from api import DOCS, retrieve

def run(question):
    source = retrieve(question)
    if not source:
        return "review"
    return DOCS[source]

def main():
    db = Redis.from_url(os.getenv("REDIS_URL","redis://redis:6379"),decode_responses=True)
    try:
        db.xgroup_create("jobs","workers",id="0",mkstream=True)
    except ResponseError as exc:
        if "BUSYGROUP" not in str(exc):
            raise
    name = gethostname()
    cursor = "0-0"
    while True:
        claimed = db.xautoclaim("jobs","workers",name,60000,cursor,count=5)
        cursor, tasks = claimed[:2]
        if not tasks:
            rows = db.xreadgroup("workers",name,{"jobs":">"},count=5,block=2000)
            tasks = rows[0][1] if rows else []
        for entry, data in tasks:
            result = run(data["question"])
            with db.pipeline(transaction=True) as pipe:
                pipe.set("result:"+data["job"],result,ex=3600,nx=True)
                pipe.xack("jobs","workers",entry)
                pipe.xdel("jobs",entry)
                pipe.execute()

if __name__ == "__main__":
    main()
