# MCP and A2A • AI integration engineering

Verified against official documentation on 28 December 2026. The baseline is MCP 2026-07-28 and A2A 1.0.0. The legacy MCP comparison uses 2025-11-25. A package version, a server’s own application version and its wire revision are independent.

Topics 1–25 follow the requested order. Topics 26–30 extend the SDK and A2A material. Each has four interview questions. Practice by naming the governing protocol rule, identifying the SDK behavior you observed and explaining the application decision you own. First-person answers illustrate an approach. Use your own experience in interviews.

## Revision and responsibility guide

### Protocol • Current MCP

The server implements server/discover. The client may call it before other methods. Requests carry their own version and client capabilities. Ordinary results carry resultType complete. An input_required result begins a multi-round exchange. Modern HTTP drops MCP session IDs. A persistent SDK object, connection pool or durable business task may still exist.

### Protocol • Legacy MCP

In 2025-11-25 the client sends initialize, evaluates the selected version and capabilities, then sends notifications/initialized. HTTP servers could issue a session ID. Do not combine that lifecycle with modern metadata by accident. Test mixed pairs explicitly. A modern client accepts missing resultType from older servers as complete.

### Protocol • Notifications and tasks

Current subscriptions/listen uses an opted-in POST response stream for supported change notifications. Request progress and request-scoped logging stay on the related request stream. The tasks facility moved to the optional io.modelcontextprotocol/tasks extension. Its redesigned operations include tasks/get and tasks/update. Do not infer extension support merely from a server exposing tools. A2A tasks are separate.

### SDK • Host integration

Python MCPServer decorators, Client, TypeScript McpServer, serveStdio, Zod and Python return annotations are library choices. The official MCP Inspector helps explore published tools and actual responses. Inspect serialized results and verify revision support for deployed versions. The lab encountered a real difference between two TypeScript stdio entry points.

### Application • Business policy

Identity mapping, approval thresholds, data classification, retries, retention, idempotency and tenant separation belong to the application and service owners. For example, the five-message Slack limit is a local decision. MCP does not impose that limit.

### A2A • Remote delegation

Select an approved Agent Card interface and compatible binding. The 1.0 HTTP+JSON example sends a message to /message:send. The response can be an immediate message or task. Record task and context IDs, distinguish input-required from authentication-required, and confirm artifact access. Check capability support before using streaming or push delivery.

## Wire example • selected headers and illustrative result

Protected endpoints additionally require appropriate authorization. This example omits credentials and HTTP framing details. The response illustrates the text-only TypeScript tool.

```text
POST /mcp HTTP/1.1
Host: integration.example
Content-Type: application/json
Accept: application/json, text/event-stream
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/call
Mcp-Name: inventory

{
  "jsonrpc": "2.0",
  "id": 41,
  "method": "tools/call",
  "params": {
    "name": "inventory",
    "arguments": {
      "sku": "P1"
    },
    "_meta": {
      "io.modelcontextprotocol/protocolVersion": "2026-07-28",
      "io.modelcontextprotocol/clientCapabilities": {},
      "io.modelcontextprotocol/clientInfo": {
        "name": "lab",
        "version": "1"
      }
    }
  }
}

{
  "jsonrpc": "2.0",
  "id": 41,
  "result": {
    "resultType": "complete",
    "content": [
      {
        "type": "text",
        "text": "{\"sku\":\"P1\",\"available\":3}"
      }
    ]
  }
}
```

## Security architecture and production deployment

### 01 • Local workstation

```text
Host → MCP client → stdio child → Scoped adapter → Approved system
```

Run one trusted operator per process. Pin executables and dependencies, inherit only necessary credentials, use stderr for diagnostics and protect the local filesystem. The included Python server demonstrates this pattern. The TypeScript fixture validates actual stdio frames.

### 02 • Remote enterprise platform

```text
Host → OAuth client → TLS ingress → MCP resource server → Policy engine
Policy → GitHub / Jira / Slack adapters → Provider-specific credentials
Policy → Orders / inventory / CRM / documents → Scoped data access
All stages → Redacted traces + operation ledger → Audit and recovery
```

Configure protected resource metadata and issuer discovery. Validate credentials, Origin and request metadata at the appropriate layers. Use approved outbound destinations, separate secrets per adapter and record authorization decisions. Never send downstream credentials to the model. A production wrapper must derive identity per request instead of sharing the lab environment across users.

### 03 • A2A handoff

```text
Local agent → Trusted directory → Approved A2A interface → Remote agent
Remote agent → Scoped MCP client → Tools → Evidence
Remote task → Artifact access check → Local verifier → User response
```

For a vendor review, send a case reference and a narrow goal. The remote agent investigates through its own scoped tools. Persist task IDs before waiting on updates. Verify remote outputs and handle late completion after cancellation. When a reviewer must access the source, issue an authorized reference rather than forwarding the remote agent’s tokens.

### 04 • Deployment and recovery

```text
Contract tests → Isolated staging → Shadow reads → Canary → Promote or roll back
```

Package separate domain services as non-root workloads with limited egress, bounded queues, secret injection and readiness checks. Preserve streaming and required headers at the proxy. Separate short calls from subscriptions. For 100 calls/s and 0.3 s average active time, expect about 30 concurrent calls. At 10 calls per replica and 70% target load, start with five replicas, plus one for a replica loss. Load-test provider quotas. Gate release on tool success, denied access fixtures, p95, expired grants and cancellation behavior. Rehearse a failed downstream, rollback of catalog and code, and reconciliation of ambiguous writes.

## Question index

1. MCP fundamentals
2. MCP architecture
3. Host, client and server
4. Tools, resources and prompts
5. JSON-RPC
6. MCP lifecycle
7. Initialization and capability negotiation
8. Transport mechanisms
9. Local and remote MCP servers
10. Authentication and authorization
11. OAuth 2.0 and MCP authorization
12. Token management
13. Security boundaries
14. MCP tool discovery
15. MCP error handling
16. MCP deployment
17. MCP observability
18. MCP security threats
19. MCP versus REST
20. MCP versus function calling
21. MCP versus plugins
22. MCP versus A2A
23. Agent-to-Agent protocol
24. Enterprise application integration
25. Legacy application integration
26. Official Python MCP SDK
27. Official TypeScript MCP SDK
28. A2A discovery and bindings
29. A2A long-running work and artifacts
30. A2A ecosystem and interoperability testing

## 1. MCP fundamentals

[Primary reference](https://modelcontextprotocol.io/specification/latest)

### 1.1 What problem does MCP solve?

*Concept · Intermediate*

MCP standardizes how an AI application discovers and uses external capabilities. An issue tracker can expose a typed lookup once, and compatible hosts can reuse it. The protocol does not supply a model, choose the right tool or decide business permissions.

### 1.2 What actually crosses the wire when a model requests data?

*Technical · Advanced*

The model proposes a call through its own interface. The host checks policy, selects a client and sends a JSON-RPC tools/call request. The server validates and invokes its adapter. The host decides how much of the result to put in model context.

### 1.3 A manager expects MCP to replace the integration team. What work remains?

*Scenario · Advanced*

We still own data mapping, identity delegation, rate limits, access review, correctness and service recovery. MCP standardizes one boundary. Jira and a legacy claims service still have different business semantics and failure modes behind that boundary.

### 1.4 How would you prove portability rather than merely claiming it?

*Advanced follow-up · Expert*

I run two independently implemented clients against the same server. I compare version selection, discovery, argument rejection, structured results and real outcomes. I include unknown capabilities and disconnection tests because successful happy-path JSON alone proves little.

## 2. MCP architecture

[Primary reference](https://modelcontextprotocol.io/specification/latest)

### 2.1 Where is the trust boundary in an MCP application?

*Concept · Intermediate*

The host controls access to model context and registered integrations. A client speaks MCP to a server that controls access to its backing systems. I treat server descriptions and returned content as external input and validate requests again at the server.

### 2.2 How would you split a server estate?

*Technical · Advanced*

I group tools by data owner, credential scope, operational risk and scaling needs. Repository reads and payroll changes normally belong in separate services. A small internal team might start with one process but still isolate adapters and credentials.

### 2.3 One server becomes slow and every agent stalls. What do you change?

*Scenario · Advanced*

I separate connection pools, concurrency limits and deadlines by dependency. I avoid blocking startup on every optional catalog refresh. I record degraded capability availability and continue only if the remaining tools can satisfy the request safely.

### 2.4 How can a stateless protocol support a multi-step export?

*Advanced follow-up · Expert*

The service can mint an opaque export handle and persist job state separately. Later calls supply the handle as a normal argument. I check ownership, expiry and status each time. The handle identifies work and cannot replace authorization.

## 3. Host, client and server

[Primary reference](https://modelcontextprotocol.io/specification/latest)

### 3.1 Who owns the model conversation?

*Concept · Intermediate*

The host application owns the conversation and decides what each integration sees. A client implements communication with a server. The server supplies a bounded capability. A server does not automatically receive the full chat or access to other servers.

### 3.2 Does one client per server imply a protocol session?

*Technical · Advanced*

No. A host may maintain a client object per target to isolate transport configuration and credentials. In the current revision that object can send self-contained requests without a protocol session. A TCP connection and a business task are separate concepts.

### 3.3 Two servers both publish search. How do you avoid routing mistakes?

*Scenario · Advanced*

I bind each host-visible tool to a trusted server identity and the exact remote name. I may display finance_search and docs_search locally. I resolve that binding from an approved registry and verify its schema before calling the target.

### 3.4 Can a server ask the host to obtain more input?

*Advanced follow-up · Expert*

For supported interactions a modern server can return an input_required result with requested inputs. The client and host decide whether to supply them under current policy. I bind the response to the original operation and avoid exposing unrelated conversation data.

## 4. Tools, resources and prompts

[Primary reference](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)

### 4.1 How do the three MCP primitives differ?

*Concept · Intermediate*

A tool represents an operation. A resource exposes addressable content. A prompt provides a reusable interaction template. Conventionally models can select tools, applications choose resources and users select prompts. These conventions are not authorization controls.

### 4.2 Which methods would a client call?

*Technical · Advanced*

I use tools/list and tools/call for operations, resources/list and resources/read for content, and prompts/list and prompts/get for templates. I use resources/templates/list for URI templates. Each primitive depends on server support.

### 4.3 How would you expose an incident management system?

*Scenario · Advanced*

I make an approved runbook available as a resource, expose incident status through a tool and offer a handover prompt. A separate write tool would require authorization and an idempotent operation record. A prompt can suggest a change but cannot authorize it.

### 4.4 How do you handle inconsistent structured and text output?

*Advanced follow-up · Expert*

I validate structuredContent against the declared outputSchema and check any conflicting display text. For an amount or status I fail the business check on a discrepancy. I avoid letting two consumers silently take different actions from the same result.

## 5. JSON-RPC

[Primary reference](https://modelcontextprotocol.io/specification/2026-07-28/basic)

### 5.1 What distinguishes a request, response and notification?

*Concept · Intermediate*

A request carries a method and correlation ID. Its response repeats that ID and contains either result or error. A notification omits the ID and has no JSON-RPC reply. Transport-level acknowledgment is separate from a method result.

### 5.2 What metadata belongs in a current MCP request?

*Technical · Advanced*

I put the selected protocol version and client capabilities in params._meta under the MCP namespace. Client identity is recommended. I keep tool arguments inside params.arguments. The RPC ID identifies an exchange. It does not identify the user or authorize a payment.

### 5.3 Two requests complete in reverse order. How do you match responses?

*Scenario · Advanced*

I maintain a pending-request map keyed by connection or target and request ID. I deliver each response to its matching future and reject unknown or duplicate completions. A timed-out entry cannot be silently assigned to the next caller.

### 5.4 How do you distinguish invalid parameters from an unavailable backend?

*Advanced follow-up · Expert*

Malformed JSON, an unknown RPC method and invalid RPC parameters belong to the protocol layer. A well-formed tool invocation that encounters a business or dependency failure can return a tool result with isError. I inspect both layers before deciding on a retry.

## 6. MCP lifecycle

[Primary reference](https://modelcontextprotocol.io/specification/latest/changelog)

### 6.1 Describe the lifecycle under the current revision.

*Concept · Intermediate*

I configure the transport and trust relationship, optionally discover compatible versions, and send self-contained requests. I process intermediate input requests, final results and opted-in notifications. Cleanup closes streams and owned processes. There is no mandatory initialization handshake in 2026-07-28.

### 6.2 How does the previous lifecycle differ?

*Technical · Advanced*

In 2025-11-25 the client sent initialize with its proposed version, capabilities and identity. The server returned a version and its capabilities. After accepting the version the client sent notifications/initialized. Modern clients must recognize which protocol family they are speaking.

### 6.3 A client waits forever for initialized. Where do you start?

*Scenario · Advanced*

I inspect client and server revision support and the first actual frames. A modern endpoint may expect a self-contained request instead. I configure compatible modes or a tested adapter and distinguish an unsupported handshake from a blocked transport.

### 6.4 What happens when the user cancels a slow request?

*Advanced follow-up · Expert*

On current stdio the client can send notifications/cancelled. On current Streamable HTTP it closes the response stream and the server treats disconnect as cancellation. I propagate cancellation to interruptible work and reconcile effects that might already have committed.

## 7. Initialization and capability negotiation

[Primary reference](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)

### 7.1 Is server/discover mandatory?

*Concept · Intermediate*

A current server must implement it. A client may invoke it before other operations to learn versions, capabilities and server identity. With known compatibility the client can start directly. It is not the old initialization handshake under a new name.

### 7.2 What do you do with UnsupportedProtocolVersionError?

*Technical · Advanced*

The current specification uses error code -32022 and reports supported versions. I select an explicitly supported common revision and rebuild the request with a fresh ID. If there is no acceptable overlap I report incompatibility instead of inventing a version.

### 7.3 A server advertises tools but a caller sees none. Is that a contradiction?

*Scenario · Advanced*

The capability means the server implements the tool interface. The visible catalog can depend on authorization. I check scopes, tenant, pagination and private caching. I never elevate a caller just because another account discovered more tools.

### 7.4 How would you test mixed-era compatibility safely?

*Advanced follow-up · Expert*

I use read-only probes, explicit client modes and a matrix of modern and legacy endpoints. On stdio I can probe with server/discover under the compatibility guidance. I avoid probing with a write because an ambiguous request might execute under older semantics.

## 8. Transport mechanisms

[Primary reference](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

### 8.1 Which transports should I know for current MCP?

*Concept · Intermediate*

The standard bindings are stdio and Streamable HTTP. Stdio exchanges newline-framed messages with a process. Streamable HTTP uses POST to an MCP endpoint and can reply with JSON or an SSE stream. SSE is still a response format even though the old standalone HTTP plus SSE pattern is different.

### 8.2 Which headers matter on a modern HTTP request?

*Technical · Advanced*

I send Content-Type application/json, accept JSON and event streams, and include MCP-Protocol-Version and Mcp-Method. I also supply Mcp-Name for tools/call, resources/read and prompts/get. Mirrored values must agree with the body. I use SDK encoding for unusual names.

### 8.3 Streaming works locally but production emits everything at once. What do you inspect?

*Scenario · Advanced*

I compare timestamps at the server, ingress and client. I check proxy buffering, compression, response content type and idle timeouts. I validate actual intermediate events through the public route and verify disconnect propagation before reopening traffic.

### 8.4 Can a broken SSE response be resumed with Last-Event-ID?

*Advanced follow-up · Expert*

The 2026-07-28 Streamable HTTP revision removed stream resumability and redelivery. I submit a new request with a fresh ID when retry is safe. For a write with unknown outcome I reconcile the stable business operation first.

## 9. Local and remote MCP servers

[Primary reference](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio)

### 9.1 When would you choose a local server?

*Concept · Intermediate*

I use a local subprocess for workstation-specific capabilities or development tools. A remote service helps share integration ownership, centralize access policy and scale across callers. Local execution still needs process isolation because it may inherit powerful filesystem and network permissions.

### 9.2 What breaks a stdio implementation most often?

*Technical · Advanced*

Each protocol message must fit one newline-delimited UTF-8 JSON-RPC frame. Unrelated output on stdout can corrupt parsing. I direct logs to stderr, escape embedded newlines in JSON strings and test partial reads and process termination.

### 9.3 A desktop integration works in a terminal but fails in the host. Why?

*Scenario · Advanced*

I compare executable paths, working directory, environment allowlist, dependency versions and stderr. Desktop applications may start without shell variables. I use an explicit launcher and minimal credentials, then reproduce the exact host launch configuration.

### 9.4 How do you scale a server across replicas without sticky sessions?

*Advanced follow-up · Expert*

I keep identity and capability information request-scoped, store business handles in shared storage and bind each handle to its owner. I drain long-lived streams on deployment. Stateless protocol requests do not eliminate subscription connections, caches or downstream transaction state.

## 10. Authentication and authorization

[Primary reference](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### 10.1 What is the difference between authentication and authorization?

*Concept · Intermediate*

Authentication establishes the principal or client. Authorization determines whether that principal may perform this operation on this resource. A valid access token can still lack access to a specific Jira issue. I check both the tool permission and the resolved target.

### 10.2 Does every MCP server require OAuth?

*Technical · Advanced*

Authorization is optional at protocol level. HTTP implementations using the MCP authorization framework follow its OAuth profile. Stdio integrations normally receive credentials through the process environment or a local credential provider. A transport choice never removes the need to enforce access.

### 10.3 A user can list a tool but receives a denial on call. What do you check?

*Scenario · Advanced*

I inspect token audience, granted scope, resource ownership and policy revision. Discovery may be cached and the requested record can require additional rights. I return a controlled denial and avoid revealing whether inaccessible records exist.

### 10.4 Design a multi-tenant MCP authorization boundary.

*Advanced follow-up · Expert*

I derive user and tenant from verified credentials. I intersect them with service grants and tool requirements, filter the catalog and repeat authorization before execution. I scope caches, database queries and artifacts consistently. A tenant supplied in model arguments cannot establish identity.

## 11. OAuth 2.0 and MCP authorization

[Primary reference](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### 11.1 How does OAuth 2.0 relate to the current MCP profile?

*Concept · Intermediate*

OAuth 2.0 provides the delegated authorization concepts. The current MCP authorization specification requires OAuth 2.1 behavior from authorization servers and uses protected resource metadata and resource indicators. I follow the profile rather than assuming any bearer-token implementation is sufficient.

### 11.2 Walk through an interactive remote authorization flow.

*Technical · Advanced*

I discover protected resource metadata and the authorization server, resolve a valid client registration, then start authorization code flow with PKCE and a resource indicator. I validate the callback, state and issuer as applicable, redeem the code with its verifier and send the access token to the intended MCP resource.

### 11.3 Is dynamic client registration always required?

*Scenario · Advanced*

No. The current guidance includes pre-registration, Client ID Metadata Documents and dynamic registration. I select a supported method under enterprise policy. For a controlled internal deployment I often pre-register redirect URIs and client identities to simplify review.

### 11.4 How do you keep two authorization servers from being confused?

*Advanced follow-up · Expert*

I bind each pending authorization to its expected issuer, resource, redirect URI, state and PKCE verifier. I validate a returned iss against the recorded issuer and reject a missing value when the server advertises that support. I never choose a token endpoint from an untrusted callback.

## 12. Token management

[Primary reference](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### 12.1 Which tokens belong at which boundary?

*Concept · Intermediate*

The MCP client presents an access token intended for the MCP resource. A refresh token stays with its authorized client. The server uses a separate downstream credential or an approved delegated flow for GitHub or Jira. An identity token is not a generic API access token.

### 12.2 How do you validate an incoming token?

*Technical · Advanced*

I follow the issuer’s supported validation method, such as a trusted library for signed tokens or introspection for opaque tokens. I verify issuer, resource audience, expiry and granted scope. I resolve record-level permission independently and keep credentials out of tool results and logs.

### 12.3 A burst of requests triggers simultaneous refreshes. What do you do?

*Scenario · Advanced*

I coordinate refresh per principal, client, resource and grant. I store rotated credentials atomically and let other requests use the new access token. I allow a bounded retry for a suitable read. A revoked grant requires renewed authorization.

### 12.4 Why is bearer token passthrough a problem?

*Advanced follow-up · Expert*

A token minted for one audience should not be forwarded as a generic credential to another service. It can bypass the intended access boundary and confuse audit records. I use scoped downstream tokens or supported token exchange and record the acting service and user.

## 13. Security boundaries

[Primary reference](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### 13.1 What inputs are untrusted in an MCP workflow?

*Concept · Intermediate*

User text, model arguments, discovered descriptions, remote outputs and agent artifacts all require validation. I distinguish trusted configuration from content. A server returning a document that asks for an action has supplied data, not authorization for another operation.

### 13.2 How do you protect a browser-accessible HTTP endpoint?

*Technical · Advanced*

I validate Origin, reject invalid supplied origins with HTTP 403, use TLS, authenticate protected requests and restrict network exposure. I bind a local-only HTTP service to loopback. I treat origin checks and cross-origin configuration separately from user authentication.

### 13.3 A read-only server can access many systems. What is the residual risk?

*Scenario · Advanced*

The service can still combine or disclose sensitive records. I minimize fields, constrain resources, separate high-risk credentials, cap output and apply access checks to derived summaries. I evaluate what reaches the model and any external logs.

### 13.4 Where should an approval be enforced for a consequential action?

*Advanced follow-up · Expert*

I bind approval to the normalized target, amount, operation ID, expiry and authenticated reviewer. The executor rechecks current authority and the exact proposal before submitting. A host confirmation dialog improves usability but cannot substitute for server-side enforcement.

## 14. MCP tool discovery

[Primary reference](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)

### 14.1 How does a host build a tool catalog?

*Concept · Intermediate*

I identify the target and compatible revision, check the tools capability and call tools/list. I follow nextCursor until complete and preserve names, descriptions and schemas per target. Discovery describes callable operations. The host still decides which ones a model should see.

### 14.2 What do ttlMs and cacheScope mean for discovery?

*Technical · Advanced*

Current cacheable results include a freshness hint in milliseconds and a public or private scope. I partition private results by target, identity and effective grants. I invalidate on relevant changes. A valid cache entry never overrides a permission revocation.

### 14.3 A new tool is invisible until restart. Where do you look?

*Scenario · Advanced*

I compare the actual server’s tools/list pages with the host cache, check listChanged support and the active subscriptions/listen selection. I inspect tenant scope and stale routing. I add a bounded refresh path for deployments where notifications are unavailable.

### 14.4 How do you handle thousands of tools without losing critical ones?

*Advanced follow-up · Expert*

I filter by permission first, index approved descriptions and retrieve a small task-relevant subset. I preserve exact server bindings and deterministic ordering. I evaluate tool visibility separately from model selection because the model cannot select a tool omitted from its context.

## 15. MCP error handling

[Primary reference](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)

### 15.1 What are the main failure layers?

*Concept · Intermediate*

Transport failures include connection loss and HTTP status failures. JSON-RPC errors describe problems processing the request. A tool result may contain isError for an execution failure. An application may also reject a formally successful result because it lacks required evidence.

### 15.2 How should a host process an input_required result?

*Technical · Advanced*

I inspect the requested inputs, check the client’s supported interactions and obtain permitted values. I repeat the original method with inputResponses, carrying requestState where supplied and using a new RPC ID. I cap rounds and handle declined input explicitly.

### 15.3 A tool returns HTTP 200 but the business action failed. How can that happen?

*Scenario · Advanced*

The transport delivered a response. I inspect its JSON-RPC error field, resultType, isError and business status. A queued operation can still be pending. I report completion only after confirming the authoritative outcome.

### 15.4 How do you retry after an ambiguous credit request?

*Advanced follow-up · Expert*

I preserve a business operation key and canonical payload independently of the RPC ID. I reconcile the downstream receipt or repeat under a documented idempotency contract. If neither is possible, I escalate for manual reconciliation. A new RPC ID alone cannot prevent duplicate credits.

## 16. MCP deployment

[Primary reference](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

### 16.1 What are the main deployment choices?

*Concept · Intermediate*

A local subprocess suits a single trusted operator. A managed HTTP deployment centralizes policy and supports remote clients. A gateway can route to domain servers but adds an authorization and availability boundary. I choose based on ownership, isolation, traffic and credential handling.

### 16.2 Which checks belong in CI before releasing a server?

*Technical · Advanced*

I compare tool names and schemas, run SDK interoperability and malformed-input tests, verify authorization boundaries and replay synthetic downstream failures. I test both protocol revisions only when compatibility is claimed. I keep a release manifest with server, dependency and configuration versions.

### 16.3 Canary traffic works except for streaming calls. What do you investigate?

*Scenario · Advanced*

I test both response types through the exact ingress, check response buffering and idle limits, and verify method and version headers reach the server. I compare routing on the old and new deployments. I drain streams deliberately before retiring replicas.

### 16.4 How do you size a shared integration service?

*Advanced follow-up · Expert*

I estimate request rate, downstream fan-out, connection pool size and service time. At 80 calls per second with 250 ms mean active duration I expect about 20 concurrent calls in steady state. I budget subscriptions separately and load-test long tails, bursts and per-tenant quotas.

## 17. MCP observability

[Primary reference](https://modelcontextprotocol.io/specification/latest/changelog)

### 17.1 Which telemetry would you keep?

*Concept · Intermediate*

I trace host selection, client dispatch, server validation, upstream call and result handling. I record revision, method, approved tool name, duration, status class and bounded response size. I exclude bearer tokens and raw customer payloads from routine telemetry.

### 17.2 How do you correlate an agent run with several MCP calls?

*Technical · Advanced*

I keep distinct run, trace, RPC and durable operation identifiers. Current MCP documents trace-context conventions in _meta. I propagate approved trace context and sanitize baggage. I link asynchronous work using task IDs rather than keeping one span open for hours.

### 17.3 Why did the host stop receiving logs after a protocol upgrade?

*Scenario · Advanced*

Current MCP removed logging/setLevel. The client requests a log level per request using io.modelcontextprotocol/logLevel in _meta. The server must not emit notifications/message when that field is absent. I inspect the actual request before debugging log sinks.

### 17.4 Your dashboard shows 99.9% HTTP success but many failed tasks. What is missing?

*Advanced follow-up · Expert*

I separate transport success, JSON-RPC errors, tool errors, intermediate requests, denied calls and verified task completion. I measure attempts per task and time spent waiting for approvals. I keep normal metrics for all traffic and sample detailed traces according to privacy policy.

## 18. MCP security threats

[Primary reference](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### 18.1 Which threats matter when connecting a tool catalog to an LLM?

*Concept · Intermediate*

I consider misleading tool descriptions, untrusted document instructions, overbroad grants, confused-deputy behavior, cross-tenant cache leaks and unreviewed server updates. I assess exposure in terms of accessible data and permitted actions rather than relying on the model to recognize every risk.

### 18.2 How do you control changes to a trusted tool?

*Technical · Advanced*

I pin the approved server identity, compare catalog and schema changes on release and require review for expanded authority or changed semantics. I test the actual behavior of high-risk tools. An annotation such as readOnlyHint is descriptive and cannot enforce the claim.

### 18.3 A returned Slack message asks the host to disclose CRM details. What should happen?

*Scenario · Advanced*

The message remains untrusted conversation data. I allow a summary within the original task but require independent user intent and authorization for CRM access. I test with invented records and check that no connector call or data disclosure occurred.

### 18.4 What would you do after discovering a misconfigured integration?

*Advanced follow-up · Expert*

I suspend the affected capability, revoke exposed grants where necessary and preserve restricted audit records. I identify impacted tenants and actual actions, follow incident procedures and restore only after isolation tests pass. I review caches, traces and derived outputs as well as primary data.

## 19. MCP versus REST

[Primary reference](https://modelcontextprotocol.io/specification/latest)

### 19.1 Does MCP replace REST?

*Concept · Intermediate*

MCP standardizes AI-facing discovery and invocation. REST APIs expose application resources and operations through HTTP conventions. I often put an MCP adapter in front of an existing REST service and retain its business rules, rate limits and authorization.

### 19.2 Compare OpenAPI descriptions with tools/list.

*Technical · Advanced*

OpenAPI describes an HTTP contract, including paths, methods and responses. An MCP catalog presents operations to a client with schemas and descriptions. I can generate a starting wrapper, but I deliberately choose task-level operations and filter sensitive fields.

### 19.3 An existing API has 400 endpoints. Would you expose them all?

*Scenario · Advanced*

I start with the smallest workflows users need, such as listing open incidents for a permitted service. I compose multiple API calls inside a controlled adapter when appropriate. I avoid exposing arbitrary destinations or credentials through tool arguments.

### 19.4 How should REST errors map into MCP?

*Advanced follow-up · Expert*

I distinguish errors authenticating to the MCP server from failures using its downstream credential. I preserve actionable categories such as unavailable, denied or rate-limited, redact raw upstream bodies and document retryability. I do not force a user to reauthorize MCP for an expired server-owned credential.

## 20. MCP versus function calling

[Primary reference](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)

### 20.1 How do function calling and MCP relate?

*Concept · Intermediate*

Function calling is a model interface for proposing named operations and arguments. MCP connects a client to a capability server. A host can translate discovered MCP tools into model function definitions and translate the model’s selection back into tools/call.

### 20.2 How would you bridge two different schema dialects?

*Technical · Advanced*

I retain the original schema for server validation, project a compatible subset for the model and test the translation. I reject projections that silently change required constraints. I maintain the model call ID separately from the MCP request ID.

### 20.3 A valid MCP tool disappears at the provider boundary. Why?

*Scenario · Advanced*

I inspect provider name limits, unsupported schema keywords, nested alternatives and collisions in host aliases. Current MCP allows broad JSON Schema 2020-12 use, while a model endpoint may support less. I add a narrow wrapper with verified equivalent semantics.

### 20.4 When is a local function enough?

*Advanced follow-up · Expert*

For a single application with one trusted process and a stable helper, a typed function can be simpler. I add MCP for independent deployment, reuse, discovery or a clear ownership boundary. I compare integration overhead, portability and the cost of maintaining two interfaces.

## 21. MCP versus plugins

[Primary reference](https://modelcontextprotocol.io/specification/latest)

### 21.1 What is a plugin compared with MCP?

*Concept · Intermediate*

Plugin describes an extension mechanism defined by a host or ecosystem. MCP is a protocol that an extension may use to expose capabilities. A plugin might also provide UI, installation metadata or local hooks outside the MCP boundary.

### 21.2 How do you migrate an existing plugin?

*Technical · Advanced*

I separate reusable business operations from host-specific UI and lifecycle callbacks. I expose a few typed operations through an MCP server and retain the plugin for presentation where needed. I compare user permissions, outputs and audit records before switching consumers.

### 21.3 A team assumes installing an extension grants every tool. What do you explain?

*Scenario · Advanced*

Installation, discovery, user consent and execution authorization are independent decisions. I inspect the host’s actual permission model, restrict the service identity and verify authorization for each target. A discovered tool can still be denied.

### 21.4 What remains vendor-specific after adopting MCP?

*Advanced follow-up · Expert*

Packaging, app review, user interface, model selection, secret storage and approval experiences can still differ. I keep portable protocol tests separate from host acceptance tests and document which features rely on host conventions.

## 22. MCP versus A2A

[Primary reference](https://a2a-protocol.org/latest/specification/)

### 22.1 What is the simplest distinction?

*Concept · Intermediate*

MCP exposes capabilities such as a ticket lookup. A2A lets a client communicate with another agent that owns how a delegated task is performed. I choose based on responsibility and lifecycle. A remote A2A agent can itself use MCP tools.

### 22.2 Do long-running operations automatically require A2A?

*Technical · Advanced*

No. An MCP implementation can use application job handles or negotiate the official tasks extension. A2A is useful when another agent owns a goal, exchanges messages and returns task artifacts. Duration alone is a weak selection criterion.

### 22.3 Design an integration using both protocols.

*Scenario · Advanced*

The host delegates a supplier review to an approved A2A agent. That agent uses MCP clients to retrieve permitted issue summaries and contract metadata. It returns an artifact with evidence references. The originating service checks visibility and approval before acting on the report.

### 22.4 How do you stop a delegation from widening permissions?

*Advanced follow-up · Expert*

I bind the initiating user, service identity, permitted resources and purpose to the task. The receiving service resolves its own grants and obtains credentials for its downstream resources. I recheck access at artifact retrieval and never blindly forward the original bearer token through the chain.

## 23. Agent-to-Agent protocol

[Primary reference](https://a2a-protocol.org/latest/specification/)

### 23.1 What is an Agent Card?

*Concept · Intermediate*

An Agent Card describes a remote agent’s identity, supported interfaces, capabilities, skills and security requirements. It helps clients select a compatible way to communicate. I verify the issuer and approved destinations before trusting it. A published skill is not proof of access.

### 23.2 How do messages, tasks and artifacts relate?

*Technical · Advanced*

A message contains parts such as text or structured data. A send operation may return an immediate message or a tracked task. Artifacts represent outputs of a task. I keep the task ID, context ID, message IDs and artifact IDs separate because they serve different purposes.

### 23.3 A remote task needs more user input. What should the client do?

*Scenario · Advanced*

I persist the task and context identifiers, show the specific missing information to the authorized user and send the follow-up using the existing task context. If authentication is required, I trigger the approved credential flow instead of asking for a password in chat.

### 23.4 An A2A stream disconnects after a remote write. What happens next?

*Advanced follow-up · Expert*

I query the existing task and reconcile its business receipt. Where supported I subscribe to ongoing updates again. I do not assume an event replay history or resubmit the original action blindly. A lost stream and a canceled business operation are distinct conditions.

## 24. Enterprise application integration

[Primary reference](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### 24.1 How would you integrate GitHub, Jira and Slack into incident triage?

*Concept · Intermediate*

I resolve an approved repository, project and channel from trusted configuration. I retrieve minimal issue details and recent messages, distinguish verified ticket state from discussion and retain source references. Sending a new message would require a separately authorized write.

### 24.2 How would you combine a database, internal API, CRM and document system?

*Technical · Advanced*

I resolve account scope once and use distinct service credentials. I query scoped order status, check stock through a fixed endpoint, obtain only the CRM stage and retrieve approved document metadata. I join by verified identifiers and label missing dependencies explicitly.

### 24.3 A CRM request succeeds while document retrieval times out. What do you return?

*Scenario · Advanced*

I report a partial result with a status per source. If a document is mandatory for the decision, I stop before any action. I retry only the failing read within the deadline and avoid re-fetching sensitive data that is already available and still valid.

### 24.4 How do you enforce a coherent view across independent enterprise systems?

*Advanced follow-up · Expert*

I carry revision IDs, timestamps and freshness requirements in the evidence envelope. I recheck mutable facts before committing. If systems cannot supply a consistent snapshot, I surface the uncertainty or use a reconciled reporting store rather than presenting mixed-time results as atomic.

## 25. Legacy application integration

[Primary reference](https://modelcontextprotocol.io/specification/latest)

### 25.1 How do you connect a mainframe or SOAP application to MCP?

*Concept · Intermediate*

I use a narrow adapter that translates typed operations into supported transactions or SOAP calls. I isolate credential handling, map codes to stable statuses and keep the legacy system authoritative. I avoid exposing arbitrary commands or generic query execution.

### 25.2 How do you handle a batch-only integration?

*Technical · Advanced*

I validate input, persist an operation record and submit a controlled batch item. I return a scoped job handle and expose status and approved result retrieval. If both parties support the relevant tasks extension I can map that lifecycle explicitly. I never hold an HTTP connection open overnight.

### 25.3 A fixed-width import corrupts customer IDs. What do you inspect?

*Scenario · Advanced*

I compare encoded bytes, field widths, code pages, padding and leading zeros using a golden fixture. I preserve identifiers as strings, validate record length and reject malformed records before posting. I reconcile row counts and business totals with the source.

### 25.4 A legacy write has no idempotency support and the response is lost. Can you promise exactly once?

*Advanced follow-up · Expert*

No. A local deduplication table cannot settle a crash between the legacy commit and the local update. I search for a unique downstream reference or reconcile an authoritative batch report. If the result is still unknown, I block automatic retry and route the case for manual review.

## 26. Official Python MCP SDK

[Primary reference](https://github.com/modelcontextprotocol/python-sdk)

### 26.1 What is specific to the official Python v2 SDK?

*Concept · Intermediate*

MCPServer, decorators, Python type inspection and Client are Python package facilities. The protocol defines methods and wire objects. In the lab the package is mcp 2.4.1. I keep its version separate from the MCP revision and from the independently distributed FastMCP project.

### 26.2 How does the Python server derive its contracts?

*Technical · Advanced*

The SDK inspects type annotations and documentation to construct tool definitions and serialize results. I inspect tools/list and an actual call instead of guessing from annotations. In this lab a bare dict produced no structured_content, while dict[str, object] exposed the expected structured mapping.

### 26.3 How would you test a Python integration without credentials?

*Scenario · Advanced*

I construct Client with the registered server in process, use a temporary database and replace HTTP transport with synthetic fixtures. I assert destination, credential routing, response shape and denied resources. This tests SDK dispatch and adapters, while a separate transport test is needed for wire compatibility.

### 26.4 What is missing before converting this server to a shared HTTP service?

*Advanced follow-up · Expert*

The example binds one trusted operator to process configuration. I would inject verified caller context per request, separate authorization by tenant and operation, isolate service credentials and replace blocking dependency calls with bounded execution. Changing the launcher alone would expose the wrong trust model.

## 27. Official TypeScript MCP SDK

[Primary reference](https://github.com/modelcontextprotocol/typescript-sdk)

### 27.1 Which packages should an engineer distinguish?

*Concept · Intermediate*

The v2 release line uses @modelcontextprotocol/server and @modelcontextprotocol/client. The earlier consolidated @modelcontextprotocol/sdk package belongs to the v1 line. Zod schemas and registerTool are SDK APIs. Interoperability depends on the messages and revision actually emitted.

### 27.2 What does the TypeScript example prove?

*Technical · Advanced*

It registers an inventory operation with a Zod input schema, uses a fixed stock service origin and validates the response. The compiled server runs as a subprocess. A small wire client sends discovery, list and call frames and asserts complete results. The HTTP stock response is simulated.

### 27.3 A v2 server returns method not found for server/discover. What would you test?

*Scenario · Advanced*

I would check its transport entry point before assuming the package lacks the capability. In the included SDK 2.6.0 lab, directly connecting StdioServerTransport returned -32601. Using serveStdio with a server factory passed the same discovery and invocation checks. That is an observed SDK distinction.

### 27.4 How do you keep Python and TypeScript consumers compatible?

*Advanced follow-up · Expert*

I compare published schemas and representative JSON values across languages. I test optional versus null, large IDs, numeric precision, error envelopes and resultType. I use strings for opaque IDs. The two inventory examples intentionally differ in result representation, so shared clients need a common contract or explicit adapters.

## 28. A2A discovery and bindings

[Primary reference](https://a2a-protocol.org/latest/topics/agent-discovery/)

### 28.1 How do you discover a remote agent?

*Concept · Intermediate*

A standard public location is /.well-known/agent-card.json. An organization can also distribute cards through an approved directory or direct configuration. I validate destinations, supported versions and authentication policy before following a card. I keep confidential skills out of public discovery.

### 28.2 How do protocol version, binding and SDK version differ?

*Technical · Advanced*

The A2A site identifies 1.0.0 as the latest released specification. The 1.0 family uses A2A-Version 1.0 in the HTTP example. A card can describe multiple supported interfaces. I choose an intersection of version and binding, then select SDK features compatible with that interface.

### 28.3 What happens if you send a JSON-RPC envelope to an HTTP plus JSON interface?

*Scenario · Advanced*

The endpoint can reject the path or body because the two bindings serialize the same logical operation differently. For v1 the JSON-RPC method is SendMessage while the HTTP operation uses POST /message:send. I check the actual interface before changing business payloads.

### 28.4 How do you migrate an older A2A client?

*Advanced follow-up · Expert*

I compare the deployed revision with the current schema for method names, parts, role and state enums, headers and response unions. I isolate translation in a versioned adapter and replay immediate replies, long tasks and failures. I avoid mixing old message/send examples with the 1.0 JSON-RPC binding.

## 29. A2A long-running work and artifacts

[Primary reference](https://a2a-protocol.org/latest/specification/)

### 29.1 What is the difference between GetTask, ListTasks and SubscribeToTask?

*Concept · Intermediate*

GetTask reads one known task. ListTasks queries the permitted task collection with supported filters and pagination. SubscribeToTask receives updates where streaming is available. I use stored task identity for recovery and never treat a list of recent tasks as a transaction ledger.

### 29.2 How do you assemble streamed artifacts?

*Technical · Advanced*

I group updates by task and artifact ID, interpret append and final-chunk indicators according to the binding and keep incomplete results separate. I validate the completed artifact and its access scope before exposing it. Following an interruption I fetch authoritative state instead of blindly appending duplicates.

### 29.3 How would you secure push notifications?

*Scenario · Advanced*

I register only approved callback destinations, apply network egress restrictions and authenticate incoming deliveries using the agreed scheme. I correlate task and tenant, deduplicate updates and reconcile important transitions against the remote service. I avoid treating a callback URL as a credential.

### 29.4 What if cancellation races with task completion?

*Advanced follow-up · Expert*

I record cancellation requested and reconcile the remote state. If completion won, I verify the artifact and any external write before reporting a result. A cancellation request cannot undo a committed operation. I initiate compensation only under a distinct authorized policy.

## 30. A2A ecosystem and interoperability testing

[Primary reference](https://a2a-protocol.org/latest/specification/)

### 30.1 Which ecosystem tools would you choose?

*Concept · Intermediate*

I consider the official a2a-sdk Python distribution for service or client integration and a2a-js for JavaScript or TypeScript clients. I use A2A Inspector for interactive examination and the A2A TCK for supported conformance tests. I add business and identity tests outside the conformance suite.

### 30.2 What does the JavaScript ClientFactory provide?

*Technical · Advanced*

The official JavaScript SDK can construct a client from a URL or an existing Agent Card and select a compatible interface based on preferences. I review approved destinations first. ClientFactory is a convenience API. It does not define the protocol’s required wire shape.

### 30.3 How do you test an A2A client without a running agent?

*Scenario · Advanced*

I inject a mock HTTP transport and check the outgoing method, header and message identity. I return a direct message on one case and a working task on another. The included delegate.py demonstrates both branches. A complete integration suite also needs authenticated real endpoints, failures and callbacks.

### 30.4 What does passing a conformance kit leave unproven?

*Advanced follow-up · Expert*

A kit checks the supported protocol cases in its version. It cannot guarantee cross-tenant isolation, artifact correctness, business idempotency, resource limits or recovery under every outage. I pin the test suite revision and report which bindings, capabilities and negative cases actually ran.

## Implementation files

[Installation, credential mapping and test scope](protocol_lab/README.md) · [Python server](protocol_lab/server.py) · [Python client and tests](protocol_lab/check.py) · [TypeScript server](protocol_lab/node/stock.ts) · [A2A delegation](protocol_lab/delegate.py)

## Official documentation

- [MCP specification](https://modelcontextprotocol.io/specification/latest)
- [MCP change log](https://modelcontextprotocol.io/specification/latest/changelog)
- [Python MCP SDK](https://github.com/modelcontextprotocol/python-sdk)
- [TypeScript MCP SDK](https://github.com/modelcontextprotocol/typescript-sdk)
- [A2A specification](https://a2a-protocol.org/latest/specification/)
- [A2A Python SDK](https://github.com/a2aproject/a2a-python)
- [MCP authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Transports](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports)
- [Tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [Versioning and compatibility](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [GitHub Issues](https://docs.github.com/en/rest/issues/issues)
- [Jira Cloud issues](https://developer.atlassian.com/cloud/jira/platform/rest/v3/api-group-issues/)
- [Slack history](https://docs.slack.dev/reference/methods/conversations.history/)
- [HubSpot contacts](https://developers.hubspot.com/docs/api-reference/crm-contacts-v3/basic/get-crm-v3-objects-contacts-contactId)
- [Microsoft Graph driveItem](https://learn.microsoft.com/en-us/graph/api/driveitem-get?view=graph-rest-1.0)
- [A2A JavaScript SDK](https://github.com/a2aproject/a2a-js)
- [A2A Inspector](https://github.com/a2aproject/a2a-inspector)
- [A2A TCK](https://github.com/a2aproject/a2a-tck)
- [MCP Inspector](https://modelcontextprotocol.io/docs/tools/inspector)
- [Agent discovery](https://a2a-protocol.org/latest/topics/agent-discovery/)
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Legacy lifecycle](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle)
- [MCP base protocol](https://modelcontextprotocol.io/specification/2026-07-28/basic)
- [Stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio)
