"""Real SDK client/server, synthetic REST responses and temporary SQLite."""
import asyncio, os, sqlite3, tempfile
from pathlib import Path
from contextlib import closing
from unittest.mock import patch
import httpx
from mcp import Client
import server

def fixture(req):
    assert req.method=="GET"
    host=req.url.host
    path=req.url.path
    routes={
        "api.github.com":("/repos/acme/doc/issues/1","GH_TOKEN",dict(state="open",title="demo")),
        "api.atlassian.com":("/ex/jira/cloud/rest/api/3/issue/QA-1","JIRA_TOKEN",
            dict(fields=dict(project=dict(key="QA"),summary="demo",status=dict(name="open")))),
        "slack.com":("/api/conversations.history","SLACK_TOKEN",
            dict(ok=True,messages=[dict(ts="1",text="demo")])),
        "stock.example":("/v1/stock/P1","STOCK_TOKEN",dict(sku="P1",available=3)),
        "api.hubapi.com":("/crm/v3/objects/contacts/7","CRM_TOKEN",
            dict(properties=dict(lifecyclestage="lead"))),
        "graph.microsoft.com":("/v1.0/drives/D/items/F","GRAPH_TOKEN",
            dict(id="F",name="brief",lastModifiedDateTime="2026-01-01T00:00:00Z"))}
    expected,token,data=routes[host]
    assert path==expected and req.headers["Authorization"]=="Bearer "+token
    if host=="slack.com":
        assert req.url.params["channel"]=="C1"
    return httpx.Response(200,json=data)

async def run():
    calls=[("github_issue",{"number":1},"state","open"),
           ("jira_issue",{"key":"QA-1"},"status","open"),
           ("slack_recent",{},"messages",[{"ts":"1","text":"demo"}]),
           ("order_status",{"order":"A1"},"status","ready"),
           ("inventory",{"sku":"P1"},"available",3),
           ("crm_contact",{"contact":"7"},"stage","lead"),
           ("document_info",{"item":"F"},"name","brief")]
    async with Client(server.app) as client:
        tools=await client.list_tools()
        assert {t.name for t in tools.tools}=={c[0] for c in calls}
        for name,args,key,expected in calls:
            result=await client.call_tool(name,args)
            assert result.structured_content[key]==expected, result
            print("PASS",name)
        r=await client.call_tool("order_status",{"order":"B2"})
        assert r.structured_content["status"]=="unavailable"
        for name,args in [("document_info",{"item":"X"}),("crm_contact",{"contact":"8"}),
                          ("jira_issue",{"key":"ZZ-9"}),("inventory",{"sku":"bad/path"})]:
            assert (await client.call_tool(name,args)).is_error
        print("PASS scope and argument checks")

if __name__=="__main__":
    with tempfile.TemporaryDirectory() as tmp:
        path=str(Path(tmp)/"orders.db")
        with closing(sqlite3.connect(path)) as db, db:
            db.executescript("""CREATE TABLE orders(tenant TEXT,id TEXT,status TEXT);
            INSERT INTO orders VALUES('north','A1','ready'),('south','B2','hidden');""")
        env=dict(DB_FILE=path,TENANT="north",GH_OWNER="acme",GH_REPO="doc",JIRA_PROJECT="QA",
                 JIRA_CLOUD_ID="cloud",SLACK_CHANNEL="C1",STOCK_ORIGIN="https://stock.example",
                 CONTACT_IDS="7",DRIVE_ID="D",DOC_IDS="F")
        for n in ["GH","JIRA","SLACK","STOCK","CRM","GRAPH"]:
            env[n+"_TOKEN"]=n+"_TOKEN"
        original=httpx.Client
        def fake(**kw):
            return original(transport=httpx.MockTransport(fixture),**kw)
        with patch.dict(os.environ,env), patch.object(server.httpx,"Client",fake):
            asyncio.run(run())

