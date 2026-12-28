"""A2A 1.0 HTTP+JSON binding example. An operator supplies the approved interface."""
import httpx, uuid

def delegate(endpoint, token, case, client):
    url = httpx.URL(endpoint)
    if url.scheme!="https" or not url.host or url.userinfo or url.query or url.fragment:
        raise ValueError("Use an approved HTTPS interface")
    headers={"A2A-Version":"1.0","Content-Type":"application/a2a+json",
             "Accept":"application/a2a+json","Authorization":"Bearer "+token}
    body={"message":{"role":"ROLE_USER","messageId":str(uuid.uuid4()),
                     "parts":[{"text":"Review approved case "+case}]}}
    response=client.post(endpoint.rstrip("/")+"/message:send",headers=headers,
                         json=body,follow_redirects=False,timeout=10)
    response.raise_for_status()
    obj=response.json()
    if ("message" in obj)==("task" in obj):
        raise ValueError("Expected one message or task")
    if "message" in obj:
        return {"type":"message","parts":obj["message"]["parts"]}
    task=obj["task"]
    return {"type":"task","id":task["id"],"context":task.get("contextId"),
            "state":task["status"]["state"],"artifacts":task.get("artifacts",[])}

if __name__=="__main__":
    import json
    def fixture(req):
        assert req.url.path=="/message:send" and req.headers["A2A-Version"]=="1.0"
        message=json.loads(req.content)["message"]
        assert message["role"]=="ROLE_USER" and message["messageId"]
        if "C1" in message["parts"][0]["text"]:
            return httpx.Response(200,json={"message":{"messageId":"m1","role":"ROLE_AGENT",
                                              "parts":[{"text":"Acknowledged"}]}})
        return httpx.Response(200,json={"task":{"id":"T1","contextId":"ctx",
                              "status":{"state":"TASK_STATE_WORKING"}}})
    with httpx.Client(transport=httpx.MockTransport(fixture)) as c:
        assert delegate("https://review.example","demo","C1",c)["type"]=="message"
        assert delegate("https://review.example","demo","C2",c)["id"]=="T1"
    print("A2A message and task fixtures passed")

