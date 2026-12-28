import httpx
with httpx.Client(base_url="http://localhost:4111", timeout=30) as client:
    r = client.post("/api/agents/support/generate",
                    json={"messages":[{"role":"user","content":"Return window?"}]})
    r.raise_for_status()
    print(r.json()["text"])
