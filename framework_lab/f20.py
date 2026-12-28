import os
from openai import OpenAI

client = OpenAI(base_url="http://localhost:30000/v1", api_key="local", timeout=30)
for topic in ("cost", "latency"):
    reply = client.chat.completions.create(model=os.environ["MODEL"],
        messages=[{"role":"system","content":"Explain inference in one sentence."},
                  {"role":"user","content":topic}], max_tokens=40)
    print(reply.choices[0].message.content)
