import time
import httpx

with httpx.Client(base_url="http://api:8000", timeout=5, trust_env=False) as c:
    assert c.get("/ready").json()["ready"]
    assert c.post("/ask",json={"question":"receipt"}).json()["source"]=="p1"
    assert c.post("/ask",json={"question":"unknown"}).json()["source"] is None
    assert c.post("/ask",json={"question":""}).status_code==422
    j = c.post("/jobs",json={"question":"delivery"}).raise_for_status().json()["job"]
    for _ in range(40):
        row = c.get("/jobs/"+j).raise_for_status().json()
        if row["state"]=="done":
            break
        time.sleep(0.25)
    assert row.get("result")=="Delivery takes three days.", row
    print("API, retrieval, model, validation, queue and worker passed")
