import os, httpx

r = httpx.post("http://localhost:11434/api/chat", timeout=90, json={
    "model":os.environ["MODEL"], "stream":False, "keep_alive":"5m",
    "messages":[{"role":"user","content":"Define prefill."}]})
r.raise_for_status()
data = r.json()
print(data["message"]["content"], data.get("load_duration"))
