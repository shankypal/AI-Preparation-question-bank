# Protocol lab • local, read-only integrations

Use synthetic data first. No credentials are bundled. The MCP server is a local, single-operator reference, with seven tools and one static example resource. All tools are advertised even when configuration is missing. Configure only the connections you need and restrict which clients can launch the process. Do not expose this local example as a shared HTTP endpoint.

## Python

In a fresh virtual environment run these commands from protocol_lab. The tested interpreter was Python 3.14.3. Use normal assertions, without -O.

```sh
python -m pip install -r requirements.txt
python check.py
python delegate.py
```

check.py creates a fresh SQLite file and uses an in-process official MCP client with mocked HTTP endpoints. Expected denials can produce server error logs. Look for all seven PASS lines and the final scope check. delegate.py uses a separate HTTP mock for two A2A response forms. It is a direct HTTP+JSON binding example, not an A2A SDK or a full task manager. It assumes a trusted, preselected interface and the matching bearer scheme.

For a local stdio host configure the absolute virtual-environment Python executable as command and the absolute server.py path as its only argument. Supply the necessary environment through a trusted launcher. To exercise an actual service, provision its restricted credentials and call only a record you have permission to read. Always obtain access tokens outside the model. This lab consumes pre-issued credentials and does not implement interactive login, refresh or a production authorization server.

| Tool and sample arguments | Operator settings | Minimum intended scope |
|---|---|---|
| github_issue {"number":1} | GH_OWNER, GH_REPO, GH_TOKEN | Selected repository issue read. Repository name validator permits alphanumerics, underscore, hyphen and ! only. |
| jira_issue {"key":"QA-1"} | JIRA_CLOUD_ID, JIRA_PROJECT=QA, JIRA_TOKEN | Jira Cloud OAuth access to the selected project and issue fields. Use a bearer token for api.atlassian.com. |
| slack_recent {} | SLACK_CHANNEL, SLACK_TOKEN | History access for the configured channel and appropriate membership. Returns at most five recent records. |
| order_status {"order":"A1"} | DB_FILE, TENANT=north | Existing SQLite file with orders(tenant TEXT,id TEXT,status TEXT), unique per tenant and ID. Opened read-only. |
| inventory {"sku":"P1"} | STOCK_ORIGIN, STOCK_TOKEN | Trusted HTTPS origin with GET /v1/stock/P1 returning {"sku":"P1","available":3}. This internal API is an illustrative contract. |
| crm_contact {"contact":"7"} | CONTACT_IDS=7,8 and CRM_TOKEN | HubSpot contact read access and operator-selected ID list. Returns lifecycle stage only. |
| document_info {"item":"F"} | DRIVE_ID, DOC_IDS=F,G and GRAPH_TOKEN | Microsoft Graph access to the selected SharePoint or OneDrive items. Metadata only. |

Use comma-separated lists without spaces. Placeholder values are synthetic. The adapter intentionally supports only a restricted identifier subset. Use test tenants and least privilege. For live use keep logs restricted, sanitize SDK exception output and URLs, configure trusted certificates, enforce egress limits, verify actual account scope and handle provider-specific throttling. HTTPX uses trust_env=False and does not follow redirects. Do not pass the host's full environment into a subprocess.

## TypeScript

From protocol_lab/node, with Node 24 and npm, run the following. The lockfile records the tested server SDK 2.6.0.

```sh
npm ci --ignore-scripts
npm run build
node check.mjs
```

The check starts a real child process with fixture.mjs replacing fetch. It verifies server/discover, tools/list and tools/call on stdio. check.mjs is a minimal test for this preset sequence, not a general client. For a configured host use node with the absolute stock.js path after building, without the fixture import. Provide STOCK_ORIGIN and STOCK_TOKEN. This example returns JSON text in a content block. The Python inventory example returns structured content.

## Verification boundaries

Neither the in-process test nor the TypeScript stdio test verifies remote MCP authentication, live SaaS permissions, HTTP streaming or multi-tenant isolation. The Python and TypeScript servers are separate examples. A2A tests use synthetic responses. No full Inspector or TCK run is claimed. No real records were queried. The production architecture in the bank describes additional controls required before deployment.
