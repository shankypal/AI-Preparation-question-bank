import json
import httpx
from openai import OpenAI

def mock(req):
    assert req.url.path == "/v1/responses"
    assert json.loads(req.content)["input"] == "Hello"
    return httpx.Response(200, json={
        "id":"resp_demo","object":"response","status":"completed",
        "created_at":1,"model":"fixture",
        "output":[{"type":"message","role":"assistant","id":"msg_demo",
                   "status":"completed","content":[{"type":"output_text",
                   "text":"Hello back","annotations":[]}]}]})

def complete(client, prompt):
    r = client.responses.create(model="fixture", input=prompt, store=False)
    if r.status != "completed" or not r.output_text:
        raise RuntimeError("no complete text")
    return r.output_text

with OpenAI(api_key="test-only", base_url="https://fixture.invalid/v1",
            http_client=httpx.Client(transport=httpx.MockTransport(mock)),
            max_retries=0, timeout=5) as client:
    print(complete(client, "Hello"))
