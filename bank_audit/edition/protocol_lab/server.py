"""Bounded, read-only MCP connectors. One trusted operator per process."""
import os, re, sqlite3, json, httpx
from contextlib import closing
from pathlib import Path
from mcp.server import MCPServer

app = MCPServer("Evidence")
def setting(key):
    value = os.getenv(key, "")
    if not value or value != value.strip():
        raise ValueError("Missing or invalid configuration: "+key)
    return value

def ident(value):
    if not re.fullmatch(r"[A-Za-z0-9_!-]{1,128}", value):
        raise ValueError("Invalid identifier")
    return value

def base(key):
    url = httpx.URL(setting(key))
    if url.scheme!="https" or not url.host or url.userinfo or url.query or url.fragment or url.path!="/":
        raise ValueError("Expected trusted HTTPS origin")
    return str(url).rstrip("/")

def fetch(url, token, params=None):
    # Static operator-configured destinations. Do not forward incoming MCP credentials.
    try:
        with httpx.Client(timeout=8, trust_env=False, follow_redirects=False) as client:
            with client.stream("GET",url,params=params,
                    headers={"Authorization":"Bearer "+setting(token),"Accept":"application/json"}) as r:
                if r.status_code != 200:
                    raise RuntimeError(f"Upstream status {r.status_code}")
                buf=bytearray()
                for part in r.iter_bytes(chunk_size=16384):
                    buf.extend(part)
                    if len(buf)>1000000:
                        raise RuntimeError("Response too large")
                return json.loads(buf)
    except (httpx.HTTPError, ValueError):
        raise RuntimeError("Check upstream configuration or response") from None

def text(value):
    return str(value)[:500]

@app.tool()
def github_issue(number: int) -> dict[str, object]:
    """Read an issue or pull request summary in the configured GitHub repository."""
    if number < 1:
        raise ValueError("Positive issue number required")
    owner, repo = ident(setting("GH_OWNER")),ident(setting("GH_REPO"))
    x=fetch(f"https://api.github.com/repos/{owner}/{repo}/issues/{number}","GH_TOKEN")
    return {"number":number,"state":x["state"],"title":text(x["title"])}

@app.tool()
def jira_issue(key: str) -> dict[str, object]:
    """Read status and summary for one issue in the configured Jira Cloud project."""
    project=ident(setting("JIRA_PROJECT"))
    if not re.fullmatch(re.escape(project)+r"-[1-9]\d*",key):
        raise ValueError("Outside configured project")
    cloud=ident(setting("JIRA_CLOUD_ID"))
    x=fetch(f"https://api.atlassian.com/ex/jira/{cloud}/rest/api/3/issue/{key}",
            "JIRA_TOKEN",{"fields":"project,summary,status"})["fields"]
    if x["project"]["key"]!=project:
        raise PermissionError("Moved issue")
    return {"key":key,"summary":text(x["summary"]),"status":x["status"]["name"]}

@app.tool()
def slack_recent() -> dict[str, object]:
    """Read up to five messages in one approved Slack channel."""
    x=fetch("https://slack.com/api/conversations.history","SLACK_TOKEN",
            {"channel":ident(setting("SLACK_CHANNEL")),"limit":5})
    if x.get("ok") is not True:
        raise RuntimeError("Slack declined request")
    return {"messages":[{"ts":m["ts"],"text":text(m.get("text",""))} for m in x["messages"][:5]]}

@app.tool()
def order_status(order: str) -> dict[str, object]:
    """Read a scoped order from an existing SQLite database."""
    uri=Path(setting("DB_FILE")).resolve().as_uri()+"?mode=ro"
    with closing(sqlite3.connect(uri,uri=True)) as db:
        row=db.execute("SELECT status FROM orders WHERE tenant=? AND id=?",
                       (setting("TENANT"),ident(order))).fetchone()
    return {"status":row[0] if row else "unavailable"}

@app.tool()
def inventory(sku: str) -> dict[str, object]:
    """Read a stock level from the configured internal REST service."""
    x=fetch(base("STOCK_ORIGIN")+"/v1/stock/"+ident(sku),"STOCK_TOKEN")
    if x["sku"]!=sku or type(x["available"]) is not int:
        raise ValueError("Unexpected inventory record")
    return {"sku":sku,"available":x["available"]}

@app.tool()
def crm_contact(contact: str) -> dict[str, object]:
    """Read lifecycle stage for a permitted HubSpot contact."""
    if not re.fullmatch(r"[0-9]+",contact) or contact not in setting("CONTACT_IDS").split(","):
        raise PermissionError("Contact unavailable")
    x=fetch("https://api.hubapi.com/crm/v3/objects/contacts/"+contact,
            "CRM_TOKEN",{"properties":"lifecyclestage"})
    return {"id":contact,"stage":text(x["properties"].get("lifecyclestage"))}

@app.tool()
def document_info(item: str) -> dict[str, object]:
    """Read approved SharePoint or OneDrive document metadata through Microsoft Graph."""
    if ident(item) not in setting("DOC_IDS").split(","):
        raise PermissionError("Document unavailable")
    drive=ident(setting("DRIVE_ID"))
    x=fetch(f"https://graph.microsoft.com/v1.0/drives/{drive}/items/{item}",
            "GRAPH_TOKEN",{"$select":"id,name,lastModifiedDateTime"})
    return {"id":x["id"],"name":text(x["name"]),"modified":x["lastModifiedDateTime"]}

@app.resource("policy://support/returns")
def policy() -> str:
    return "Demo rule: verify the receipt before recommending a return."

if __name__=="__main__":
    app.run()

