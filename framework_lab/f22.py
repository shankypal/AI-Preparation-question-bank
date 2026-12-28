import os, httpx

r = httpx.post("http://localhost:8080/v1/chat/completions", timeout=60,
    json={"model":os.environ["MODEL"], "max_tokens":48, "temperature":0,
          "messages":[{"role":"user","content":"Explain GGUF briefly."}]})
r.raise_for_status()
print(r.json()["choices"][0]["message"]["content"])
