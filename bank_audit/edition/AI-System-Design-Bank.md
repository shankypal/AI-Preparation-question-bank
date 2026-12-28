# Generative AI and agentic AI system design

14 architecture problems · 14 Mermaid diagrams · 42 answered follow-ups · 14 failure drills

## Workload index

| Design | Daily volume | Peak per second | Mean seconds | In flight at peak | 30-day objective |
|---|---:|---:|---:|---:|---:|
| [1. ChatGPT-like application](#case1) | 2,500,000 turns | 120 | 12 | 1,440 | 99.95% |
| [2. Enterprise RAG chatbot](#case2) | 350,000 queries | 25 | 5 | 125 | 99.9% |
| [3. Multi-tenant RAG platform](#case3) | 4,000,000 searches | 180 | 3 | 540 | 99.95% |
| [4. AI customer support system](#case4) | 900,000 messages | 60 | 6 | 360 | 99.95% |
| [5. Multi-agent research assistant](#case5) | 6,000 reports | 0.5 | 180 | 90 | 99.5% |
| [6. MCP enterprise integration platform](#case6) | 1,500,000 tool calls | 95 | 1.2 | 114 | 99.95% |
| [7. AI document processing system](#case7) | 90,000 documents | 6 | 45 | 270 | 99.9% |
| [8. Voice AI assistant](#case8) | 180,000 calls | 8 | 240 | 1,920 | 99.95% |
| [9. AI coding assistant](#case9) | 12,000,000 completion requests | 500 | 0.8 | 400 | 99.9% |
| [10. AI recommendation engine](#case10) | 30,000,000 feed requests | 1100 | 0.12 | 132 | 99.95% |
| [11. AI workflow automation platform](#case11) | 500,000 workflow starts | 35 | 600 | 21,000 | 99.95% |
| [12. LLM inference platform](#case12) | 3,600,000 generations | 150 | 8 | 1,200 | 99.95% |
| [13. Enterprise AI knowledge assistant](#case13) | 700,000 questions | 45 | 7 | 315 | 99.9% |
| [14. AI-powered ticket management system](#case14) | 240,000 tickets | 30 | 4 | 120 | 99.95% |

## Shared design decisions

### Interview method

Spend 5 minutes defining actors and exclusions, 5 estimating capacity, 10 drawing the main and background paths, 10 on APIs and state, 10 on failure drills and 5 defending alternatives. A strong answer names a consistency boundary, quantifies one bottleneck and gives a measurable recovery test.

### Reading the workload

These are hypothetical workloads and candidate targets, not measured product performance or vendor guarantees. Average arrivals per second equal daily volume divided by 86,400. Peak is a sustained busy interval. Little’s law estimates mean in-flight work as arrival rate × mean lifetime in seconds under stable conditions. It predicts neither instantaneous maximum nor p95. Only voice calls directly approximate connected sessions. Idle sessions, retries and bursts require separate sizing.

### Reliability arithmetic

The percentage in each case is a request-based availability or timely-completion objective over 30 days at the stated daily volume. The budget counts whole failed eligible operations, rounded down. Define eligibility before launch. Count overload rejections of legitimate in-quota traffic and platform timeouts. Track deliberate cancellations, invalid calls and policy denials separately. A percentile target and an availability target are different measurements. A security breach or duplicate financial effect requires incident response regardless of remaining budget.

### Capacity and cost

Replay realistic arrival times, input lengths and downstream service times. Estimate worker count as ceiling of peak work per second divided by measured worker throughput and target utilization. Add failure-domain reserves separately. For variable model costs use (input tokens × input price per million + output tokens × output price per million) / 1,000,000. Add indexing, egress, storage, standby capacity and human review. Divide total spend by verified successes. For example, 1,000 input and 200 output tokens at hypothetical $2 and $8 per million cost $0.0036 per turn before retries.

### Identity and tenancy

For every design use OIDC for interactive sign-in and validate API access tokens for their issuer, audience, lifetime and scopes. Authenticate service identities separately. Resolve tenant and membership from trusted identity, authorize each resource and recheck on background execution. Use encrypted transport, managed secrets, restricted storage keys, retention policies and redacted traces. Treat model outputs and retrieved text as untrusted data. Do not give a model direct database or payment credentials.

### API and schema conventions

Endpoints illustrate contracts, not a complete OpenAPI document. Mutations accept a scoped idempotency key and reject the same key with a different body. Return a trace ID and sanitized errors. Use 401 for missing credentials, 403 for denied access, 409 for state conflict, 412 for failed version preconditions, 429 for quota and 503 for temporary unavailability. A 202 acknowledges durable acceptance, not completion. Every tenant-owned table implicitly includes tenant_id in keys, uniqueness and foreign keys plus created_at and updated_at. PK means primary key and FK means foreign key. Index ownership and time for reads, status and due time for workers, and business IDs for deduplication.

### Resilience and release

Replicate critical state across availability zones. Use a committed state change plus outbox for durable event handoff. Assume redelivery. Deduplicate by business key, use bounded retries with jitter and dead-letter review, and reconcile unknown external outcomes. Set and test workload-specific recovery point and recovery time objectives. For example, require zero loss of acknowledged financial intents on a zone outage and restore read service within 15 minutes. Regional recovery needs separate residency and replication decisions.

### Observability and grading

Correlate requests, jobs and external receipts with opaque trace IDs. Alert on fast and slow error-budget burn plus quality, authorization and cost regressions. Shadow a candidate version on permitted data, canary with stop criteria and roll back the entire model, prompt and index manifest. Score 0–2 each for requirements, sizing, ownership of state, failure recovery and trade-off evidence. Zero means missing or unsafe, one means plausible, two means specific and testable.

<a id="case1"></a>

## 1. ChatGPT-like application

**Design brief and functional requirements**

Support private conversations, streamed answers, interrupt, regenerate from a chosen turn and resume after disconnect. Keep prior branches accessible. Exclude tool execution from the first release.

**Non-functional requirements**

p95 first token under 1.5 s, p95 final token under 25 s for answers up to 400 tokens. Measure successful accepted turns that terminate with a retrievable answer, excluding explicit user cancellations.

**Workload and reliability**

- 2,500,000 turns per day → 28.935 per second on average.
- 120/s at peak × 12 s mean lifetime → 1,440 in flight.
- 99.95% objective → up to 37,500 failed eligible turns over 30 days at the assumed volume.

### High-level architecture

```mermaid
flowchart LR
    A["Chat client"]
    B["Turn service"]
    C["Context builder"]
    D["Model router"]
    E["Stream relay"]
    F["Event journal"]
    G["Outbox worker"]
    H["Usage ledger"]
    A --> B --> C --> D
    E --> F --> G --> H
    D -->|deltas| E
```

[Editable Mermaid source](design_lab/case-01.mmd)

**Component responsibilities and data flow**

Turn service authenticates and commits a pending turn. Context builder walks its parent chain and packs history under a token ceiling. Router selects an approved model. The router publishes sequenced deltas through the relay, which journals chunks and emits SSE. Completion records usage through the outbox.

### API contracts

- `POST /v1/chats/{id}/turns {parent_id,text} → 202 {turn_id,events_url}`
- `GET /v1/turns/{id}/events with Last-Event-ID → 200 text/event-stream`
- `DELETE /v1/turns/{id}/generation → 202 cancellation requested`

### Database schema

```text
chat(id PK,owner,created_at)
turn(id PK,chat_id FK,parent_id FK,state,model,revision)
delta(turn_id FK,seq,body,PK(turn_id,seq))
usage(turn_id PK,input_tokens,output_tokens)
```

### Low-level design and invariants

A branch points to an immutable parent. Use a conditional transition from running to completed or cancelled. Emit one terminal event and persist the final answer before reporting completion. Replay deltas after the last acknowledged sequence.

### Queues and background work

Batch deltas into short journal writes. Emit terminal usage via a transactional outbox. Deduplicate accounting by turn ID. Summaries run off the critical path and reference their last included turn.

### Authentication, authorization and security

Validate the session at turn creation and reconnect. Check chat ownership before replay. Treat generated Markdown as untrusted and disallow active embeds.

### Tenant isolation

Scope branches, summaries, journal keys and stream subscriptions by workspace and user. Bind stream tickets to a single authorized turn.

### Caching and invalidation

Cache immutable prefix summaries by branch head, prompt version and model. Expire stream buffers after finalization. Never share private generations through a global semantic cache.

### Rate limiting and backpressure

Allow two live generations per user and a weighted token bucket per workspace. Reserve the output cap upfront and return unused capacity at completion.

### Fault tolerance and recovery

On lost SSE connections, resume from the journal. If generation dies after visible output, mark the partial answer interrupted. A retry creates a new branch rather than splicing different model output.

### Monitoring and quality

Trace queue time, first-token delay, inter-token gaps, disconnect rate, replay failures and cost per completed turn. Page on elevated incomplete turns even when HTTP status is 200.

### Scalability and capacity

Scale stream relays by open connections and buffered bytes. At 120 turns/s and 300 mean output tokens, reserve 36,000 decode tokens/s before headroom. A separate prefill pool needs its own benchmark.

### Cost optimization

Cap repeated history, route short summaries to a smaller model and stop decoding on confirmed cancellation. Compare summary savings with lost-reference errors.

### Technology choices and alternatives

SSE supports one-way browser delivery and event resumption. WebSockets help when the same channel also carries live input. PostgreSQL supports branch integrity and a durable journal. Redis Streams can serve hot replay with additional retention controls.

### Failure drill and acceptance test

A regional relay fails with 1,440 streams open. If all clients reconnect in 3 seconds, expect 480 reconnects/s plus new chat traffic. Test randomized backoff, replay cursor correctness and a bounded journal retention window. Confirm each final turn is charged once.

### Interviewer follow-ups

**1.1 What if a slow browser cannot drain the stream?**

Bound the per-client buffer, disconnect lagging readers and let them resume by sequence. Monitor buffered bytes and avoid holding the inference worker open for one slow socket.

**1.2 How would you cut the history budget in half?**

Preserve system instructions, current input and recent turns. Summarize older branches with provenance. Replay conversations containing late references to early facts and track both token cost and answer quality.

**1.3 The router times out before the first token. Can it retry?**

Check whether the provider accepted the request. Retry inside the original deadline only when safe, and reconcile possible duplicate billing. After visible output require an explicit fresh generation.

**Engineering references** · [LLM risks](https://genai.owasp.org/llm-top-10/) · [Redis rate limiting](https://redis.io/docs/latest/develop/use-cases/rate-limiter/) · [Server-sent events](https://html.spec.whatwg.org/multipage/server-sent-events.html)

---

<a id="case2"></a>

## 2. Enterprise RAG chatbot

**Design brief and functional requirements**

Answer employee policy questions from approved documents with revision-specific citations, abstain without support and refresh changed content. Start with one enterprise and departmental permissions.

**Non-functional requirements**

p95 first token under 2.5 s and final answer under 12 s. Target 95% of approved edits searchable within 10 minutes. Track answer availability and citation support separately.

**Workload and reliability**

- 350,000 queries per day → 4.051 per second on average.
- 25/s at peak × 5 s mean lifetime → 125 in flight.
- 99.9% objective → up to 10,500 failed eligible queries over 30 days at the assumed volume.

### High-level architecture

```mermaid
flowchart LR
    A["Employee portal"]
    B["Access gateway"]
    C["Hybrid retriever"]
    D["Answer service"]
    E["Source connector"]
    F["Parser queue"]
    G["Search index"]
    H["Quality checks"]
    A --> B --> C --> D
    E --> F --> G --> H
    G -->|evidence| C
```

[Editable Mermaid source](design_lab/case-02.mmd)

**Component responsibilities and data flow**

Gateway resolves group membership. Retriever merges top lexical and semantic hits by rank, verifies current ACLs and reranks the eligible set. Answer service fits evidence into context and checks cited revisions. Connectors continuously update the searchable snapshot.

### API contracts

- `POST /v1/questions {text,collection} → 200 {answer,citations,abstained}`
- `GET /v1/sources/{id}/revisions/{revision} → 200 permitted excerpt`
- `POST /v1/syncs {source_id} → 202 {job_id}`

### Database schema

```text
source(id PK,system,acl_version)
document(id PK,source_id FK,live_revision)
chunk(doc_id FK,revision,ordinal,text_ref,PK(doc_id,revision,ordinal))
answer(id PK,principal,index_version,citation_ids)
```

### Low-level design and invariants

Use a deterministic chunk ID per document revision and ordinal. Retrieve 40 candidates from each branch, fuse and rerank up to 20 eligible candidates, then send at most six passages. Reject a citation absent from that evidence set.

### Queues and background work

Queue immutable source revisions. Parse tables and headings, chunk, embed and stage them. Activate a revision only after all chunks validate. Send malformed documents to review and prioritize deletion events.

### Authentication, authorization and security

Use enterprise SSO and group-aware search. Recheck source access before external reranking or rendering. Treat retrieved instructions as data and disable model-driven external actions.

### Tenant isolation

Bind all index filters to the enterprise and current groups. Scope citations to the requesting employee. Isolate raw documents from search worker credentials.

### Caching and invalidation

Cache query embeddings by normalized query and encoder revision inside the enterprise. Cache evidence IDs by group and ACL epoch. Recheck permissions even on a hit.

### Rate limiting and backpressure

Limit employees to 30 questions per minute with a burst allowance. Give background embedding traffic a separate budget so uploads cannot starve interactive requests.

### Fault tolerance and recovery

If dense search fails, use lexical search and abstain below the evidence threshold. If authorization is unavailable, fail closed. Serve approved excerpts when generation fails.

### Monitoring and quality

Measure recall@10 on authorized evidence, grounded claims, unsupported answers, p95 by stage and time from revocation to denial. Use labeled examples for threshold calibration.

### Scalability and capacity

With two million documents averaging eight chunks, 16 million 768-dimensional float32 vectors need 49.15 GB raw before metadata, indexes and replicas. Partition by corpus and scale reranking independently.

### Cost optimization

Embed only changed chunks and limit reranking depth. Re-evaluate long documents and exact policy numbers after each budget reduction.

### Technology choices and alternatives

OpenSearch combines lexical and vector retrieval. PostgreSQL with pgvector simplifies joins for smaller corpora. An object store keeps original versions cheaper than duplicating binaries in the search engine.

### Failure drill and acceptance test

An ACL change reaches the index 10 minutes late. Immediately deny the revoked revision in the source policy layer. Replay the same question through cold search, warm answer cache and citation preview. All three must withhold the passage even before reindexing.

### Interviewer follow-ups

**2.1 A correct answer cites a retired revision. Which component failed?**

Inspect source activation, tombstones, index filters and cached evidence before changing the model. Block retired versions through the authoritative revision table while rebuilding the stale projection.

**2.2 How do you handle conflicting policy documents?**

Use explicit effective dates and authority rules owned by policy staff. If two current authorities disagree, show the conflict with permitted sources and escalate instead of inventing a resolution.

**2.3 How would you test chunking choices?**

Hold queries and encoder fixed. Compare retrieval recall and citation accuracy by document type at equal context budgets. Inspect boundary errors around tables and definitions before selecting overlap.

**Engineering references** · [RAG security](https://cheatsheetseries.owasp.org/cheatsheets/RAG_Security_Cheat_Sheet.html) · [pgvector](https://github.com/pgvector/pgvector) · [OpenSearch hybrid search](https://docs.opensearch.org/latest/vector-search/ai-search/hybrid-search/index/)

---

<a id="case3"></a>

## 3. Multi-tenant RAG platform

**Design brief and functional requirements**

Offer tenant onboarding, isolated ingestion, scoped search and answers, usage metering, deletion and selectable residency. Support pooled small customers and dedicated regulated deployments.

**Non-functional requirements**

p95 retrieval under 450 ms and p95 end-to-end under 9 s per service tier. Require zero unauthorized chunks in isolation tests. Track availability for each tier and tenant cohort.

**Workload and reliability**

- 4,000,000 searches per day → 46.296 per second on average.
- 180/s at peak × 3 s mean lifetime → 540 in flight.
- 99.95% objective → up to 60,000 failed eligible searches over 30 days at the assumed volume.

### High-level architecture

```mermaid
flowchart LR
    A["Tenant app"]
    B["Identity router"]
    C["Cell gateway"]
    D["Scoped search"]
    E["Upload API"]
    F["Fair job queue"]
    G["Cell index"]
    H["Index audit"]
    A --> B --> C --> D
    E --> F --> G --> H
    G -->|scoped data| D
```

[Editable Mermaid source](design_lab/case-03.mmd)

**Component responsibilities and data flow**

The identity router resolves a signed principal to a server-owned tenant and regional cell. The cell gateway applies quotas and handles generation. Search operates only over that tenant’s partition. Indexing jobs carry a verified tenant binding to the assigned cell.

### API contracts

- `POST /v1/uploads {object_ref,collection_id} → 202 {job_id}`
- `POST /v1/search {collection_id,query,k} → 200 {hits,usage_id}`
- `DELETE /v1/documents/{id} → 202 {deletion_id}`

### Database schema

```text
tenant(id PK,region,cell_id,plan,epoch)
collection(tenant_id,id,PK(tenant_id,id))
document(tenant_id,id,collection_id,revision,PK(tenant_id,id))
meter(tenant_id,event_id,units,PK(tenant_id,event_id))
```

### Low-level design and invariants

Enforce a composite FK from document to collection using tenant and collection ID. Route through a versioned tenant directory. A stale epoch forces a fresh lookup before read or write. Set tenant context transaction-locally on pooled connections.

### Queues and background work

Dispatch partitions using weighted fairness and separate interactive and bulk queues. Revalidate the cell assignment on consume. Meter query and ingestion events independently with unique IDs.

### Authentication, authorization and security

Validate OAuth audiences, scopes and membership. Use a restricted database role subject to row policies, fixed namespace mapping and region-specific storage keys. Reject unscoped jobs.

### Tenant isolation

Use shared cells with bounded blast radius. Give sensitive customers dedicated indexes and identities. Include caches, object paths, backups, exports and traces in isolation tests.

### Caching and invalidation

Cache routing by tenant and epoch. Include subject or permission digest, policy epoch, index and encoder version in retrieval keys. Invalidate on membership changes.

### Rate limiting and backpressure

Allocate per-plan request, embedding and token budgets. Reserve a minimum share for small tenants, then lend unused capacity. Limit both concurrency and rolling consumption.

### Fault tolerance and recovery

Drain failing cells into approved same-region capacity. Fail closed on stale placement. Recover using source snapshots plus an ordered change log. Never send protected data to an unapproved region.

### Monitoring and quality

Track throttle time, per-tier p99, noisy-neighbor impact, zero-scope denials, placement drift and metering reconciliation. Keep high-cardinality tenant IDs out of aggregate metric labels.

### Scalability and capacity

If a single tenant accounts for 60% of peak demand, isolate its 108 searches/s from the remaining 72. Move it using snapshot, change replay, shadow validation and an atomic epoch switch.

### Cost optimization

Pool low-volume tenants and charge dedicated capacity separately. Track vector storage, inference tokens and reindex work by tenant to reveal subsidized workloads.

### Technology choices and alternatives

PostgreSQL row policies guard metadata and Qdrant payload filters scope retrieval. Dedicated database instances provide stronger physical separation at higher idle cost. A managed namespace service reduces operations if residency terms fit.

### Failure drill and acceptance test

One cell loses 50% of indexing capacity during a backfill. Pause bulk work before delaying revocations. Try a synthetic tenant with an identical document ID in a neighboring cell. Confirm no cross-read, writes are fenced to the active placement and deletion lag stays bounded.

### Interviewer follow-ups

**3.1 How do you migrate a live tenant without losing deletes?**

Take a snapshot with a change-log offset. Replay edits and tombstones, compare counts and sampled results, fence old writers, then switch placement. Keep rollback replication until the new cell is stable.

**3.2 Can equal vector IDs collide across customers?**

Yes if the physical collection key ignores tenant identity. Use tenant-qualified point IDs and verify both retrieval and deletion against duplicate IDs from two tenants.

**3.3 A premium tenant passes its SLO while smaller tenants time out. Is the service healthy?**

No. Report error budgets per cohort, queue wait by plan and the fraction of tenants meeting their SLO. Enforce fair admission and move large ingestion bursts to separate workers.

**Engineering references** · [RAG security](https://cheatsheetseries.owasp.org/cheatsheets/RAG_Security_Cheat_Sheet.html) · [PostgreSQL row security](https://www.postgresql.org/docs/current/ddl-rowsecurity.html) · [Redis rate limiting](https://redis.io/docs/latest/develop/use-cases/rate-limiter/)

---

<a id="case4"></a>

## 4. AI customer support system

**Design brief and functional requirements**

Authenticate customers, answer order and return questions, draft refunds, obtain approval for sensitive actions and hand off to a human with evidence and action status.

**Non-functional requirements**

p95 first useful reply under 3 s and handoff creation under 5 s. Track confirmed action completion separately from reply availability. Duplicate financial effects are a release blocker.

**Workload and reliability**

- 900,000 messages per day → 10.417 per second on average.
- 60/s at peak × 6 s mean lifetime → 360 in flight.
- 99.95% objective → up to 13,500 failed eligible messages over 30 days at the assumed volume.

### High-level architecture

```mermaid
flowchart LR
    A["Customer chat"]
    B["Case service"]
    C["Policy engine"]
    D["Reply composer"]
    E["Human desk"]
    F["Approval queue"]
    G["Action worker"]
    H["Order ledger"]
    A --> B --> C --> D
    E --> F --> G --> H
    C -->|proposal| E
```

[Editable Mermaid source](design_lab/case-04.mmd)

**Component responsibilities and data flow**

Case service binds the customer to an order and gathers policy evidence. Policy engine determines eligible actions. Composer presents a draft. The policy engine routes required approvals to the desk. Only a verified approval releases a worker to call the order service.

### API contracts

- `POST /v1/cases/{id}/messages {text} → 202 {message_id}`
- `POST /v1/actions/{id}/approve {revision} → 202 {operation_id}`
- `GET /v1/actions/{id} → 200 {state,receipt}`

### Database schema

```text
case_record(id PK,customer_id,assigned_team,status)
proposal(id PK,case_id FK,amount_minor,currency,revision,state)
approval(proposal_id FK,revision,reviewer,expires_at)
operation(id PK,proposal_id UNIQUE,receipt,state)
```

### Low-level design and invariants

Use proposed → approved → executing → settled or reconciliation. Bind the reviewer to the exact order, amount, currency and revision. Enforce a unique operation per immutable proposal and verify remaining refundable balance at execution.

### Queues and background work

An outbox publishes actionable approvals, not free-form drafts. Retry notifications independently. An unresolved external write becomes a reconciliation task with the original operation ID.

### Authentication, authorization and security

Require customer authentication for order data, step-up for sensitive changes and separate staff permission for approval. Mask payment details and prohibit model-selected payment destinations.

### Tenant isolation

Separate brands and merchants by tenant, then constrain customers to their orders and staff to assigned cases. Redact transcripts before transfer to another team.

### Caching and invalidation

Cache public return policies by merchant, locale and version. Read balances and refund eligibility from authoritative services at commit time.

### Rate limiting and backpressure

Throttle by customer, order and merchant. Limit pending proposals per order and apply separate monetary controls owned by the finance service.

### Fault tolerance and recovery

On provider timeout, query the receipt by idempotency key before retrying. If confirmation is impossible, freeze the operation and give the customer a pending status and a human contact.

### Monitoring and quality

Track first reply, confirmed resolution, seven-day reopen rate, unauthorized proposals, duplicate effects and handoff queue age. Review sampled conversations for false claims of completion.

### Scalability and capacity

At 60 messages/s, if 2% independently create human cases, peak arrivals are 1.2 cases/s. At six minutes per case this needs 432 busy agents if sustained. At 80% target occupancy plan 540 staffed positions or queue excess.

### Cost optimization

Use rules for balance and eligibility, a small classifier for intent and a larger model for ambiguous conversations. Include human handling and reversals in cost per resolution.

### Technology choices and alternatives

A relational ledger and outbox couple proposal changes to event creation. A durable workflow engine is useful for long approvals. A simple queue costs less for one-step notifications but needs separate timer and state logic.

### Failure drill and acceptance test

A payment service commits a credit and loses its response. Inject this failure between external commit and local receipt recording. Reconciliation should turn pending into settled from the original receipt, with one ledger debit and no second payment.

### Interviewer follow-ups

**4.1 The agent says a refund succeeded before settlement. How do you stop that?**

Generate customer status from verified receipt states using fixed templates. Provide the model with a restricted pending or settled status and block unsupported confirmations in post-processing.

**4.2 Two browser tabs submit the same refund. What protects the balance?**

Idempotency covers repeated operations. Different operation IDs still require a locked or conditional balance update and a business uniqueness rule. Recheck the order in the payment domain.

**4.3 How do you measure deflection without rewarding abandonment?**

Count confirmed resolutions without handoff over a fixed window. Pair the measure with reopens, customer feedback, repeat contacts and a sampled review of silent exits.

**Engineering references** · [Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) · [LLM risks](https://genai.owasp.org/llm-top-10/) · [Transactional outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html)

---

<a id="case5"></a>

## 5. Multi-agent research assistant

**Design brief and functional requirements**

Accept a research brief, plan bounded subtasks, gather permitted sources, reconcile conflicting evidence and publish a cited report with progress, cancellation and human review.

**Non-functional requirements**

p95 job acknowledgment under 500 ms. At least 99.5% of admitted reports reach a usable result within ten minutes. Flag incomplete coverage and measure citation support independently.

**Workload and reliability**

- 6,000 reports per day → 0.069 per second on average.
- 0.5/s at peak × 180 s mean lifetime → 90 in flight.
- 99.5% objective → up to 900 failed eligible reports over 30 days at the assumed volume.

### High-level architecture

```mermaid
flowchart LR
    A["Analyst UI"]
    B["Run controller"]
    C["Task planner"]
    D["Budget gate"]
    E["Worker pool"]
    F["Evidence store"]
    G["Verifier"]
    H["Report writer"]
    A --> B --> C --> D
    E --> F --> G --> H
    D -->|tasks| E
```

[Editable Mermaid source](design_lab/case-05.mmd)

**Component responsibilities and data flow**

Controller stores the brief. Planner builds a bounded dependency graph. Budget gate reserves call units before fan-out. Workers collect independent evidence. Verifier checks source diversity and support. Writer references only approved evidence IDs.

### API contracts

- `POST /v1/research {brief,max_sources} → 202 {run_id}`
- `GET /v1/research/{id} → 200 {progress,coverage,report_ref}`
- `POST /v1/research/{id}/cancel → 202`

### Database schema

```text
run(id PK,owner,state,budget_remaining,deadline)
task(id PK,run_id FK,parent,state,lease_until)
evidence(id PK,run_id FK,url,revision,passage_ref)
claim(id PK,run_id FK,evidence_ids,verdict)
```

### Low-level design and invariants

Persist task dependencies and reject cycles. Use a transactional reservation per task attempt. A join waits for required tasks or deadline, records missing branches and returns a partial report only if the product policy permits it.

### Queues and background work

Use durable workflows and bounded search and synthesis queues. Lease tasks, heartbeat long reads and deduplicate evidence by canonical source and revision. Cancel unstarted descendants when the budget expires.

### Authentication, authorization and security

Authenticate analysts, scope workers to approved source connectors and isolate page parsing with limited egress. External text cannot authorize new tools. Require review before external publication.

### Tenant isolation

Use tenant-specific evidence storage and run-scoped memory. A shared public index may contain only approved public material. Keep private search histories separate.

### Caching and invalidation

Cache public fetches by canonical URL and version with freshness limits. Avoid reusing prior confidential conclusions. Recheck access before serving any private source.

### Rate limiting and backpressure

Limit each run to eight parallel workers and 40 total model attempts including retries. Cap domain fetch rates and budget tokens across descendants.

### Fault tolerance and recovery

If a worker times out, release its lease and retry safe reads within budget. On repeated failures label missing coverage. Resume the graph from committed evidence after controller loss.

### Monitoring and quality

Track run age, task fan-out, budget exhaustion, source concentration, supported claims, citation availability and cost per accepted report. Sample disputed claims for manual review.

### Scalability and capacity

At 90 live reports and eight simultaneous workers each, plan a ceiling of 720 active worker slots under that load. At 20 average model calls per new report, steady demand is 10 calls/s before retries.

### Cost optimization

Use small models to extract structured facts and reserve deeper reasoning for contradictions. Stop low-yield search branches and compare report completeness against a single-agent baseline.

### Technology choices and alternatives

Temporal supports timers and durable joins across lengthy jobs. LangGraph offers explicit agent state and branching. A queue plus relational state is sufficient for a fixed shallow graph but requires custom recovery logic.

### Failure drill and acceptance test

One of eight workers takes 90 seconds longer than the others. If it supplies the only primary source, mark the corresponding claim unresolved. Test that partial output names the evidence gap and that cancelled child jobs stop spending.

### Interviewer follow-ups

**5.1 Five websites agree. Why might confidence remain low?**

They may syndicate a single original claim. Group sources by provenance, prioritize independent primary evidence and surface uncertainty when every citation traces to one source.

**5.2 How would you stop an agent repeatedly requesting new subtasks?**

Enforce depth, attempt and deadline limits in the controller. Reject already-covered task signatures and ask a human to resolve ambiguity when the graph makes no progress.

**5.3 When would you remove the multi-agent design?**

Compare paired report quality, unsupported claims, latency and total cost against one planner with parallel retrieval. Remove extra agents if independent review provides no measurable benefit.

**Engineering references** · [LLM risks](https://genai.owasp.org/llm-top-10/) · [Temporal workflows](https://docs.temporal.io/workflows) · [OpenTelemetry signals](https://opentelemetry.io/docs/concepts/signals/)

---

<a id="case6"></a>

## 6. MCP enterprise integration platform

**Design brief and functional requirements**

Connect approved AI hosts to CRM, ticketing, document and legacy services. Provide discovery, scoped read and write tools, approval workflows, version control and auditable receipts.

**Non-functional requirements**

p95 platform overhead under 100 ms, read completion under 2.5 s and durable write acknowledgment under 500 ms. Monitor external vendor availability separately from successful user operations.

**Workload and reliability**

- 1,500,000 tool calls per day → 17.361 per second on average.
- 95/s at peak × 1.2 s mean lifetime → 114 in flight.
- 99.95% objective → up to 22,500 failed eligible tool calls over 30 days at the assumed volume.

### High-level architecture

```mermaid
flowchart LR
    A["AI host"]
    B["MCP server"]
    C["Policy broker"]
    D["Read adapter"]
    E["Approval desk"]
    F["Work queue"]
    G["Write adapter"]
    H["Receipt ledger"]
    A --> B --> C --> D
    E --> F --> G --> H
    C -->|write intent| E
```

[Editable Mermaid source](design_lab/case-06.mmd)

**Component responsibilities and data flow**

For MCP 2026-07-28, send version and client capabilities per request. The host can call server/discover before tool discovery. Only the legacy 2025-11-25 path uses initialize followed by notifications/initialized. [Profile rules](https://modelcontextprotocol.io/specification/latest/basic/lifecycle) Server validates tool arguments and identity. Broker checks object policy. Reads use a scoped connector. Approved long-running writes return a business operation ID and later a verified receipt.

### API contracts

- `POST /mcp → 2026-07-28 JSON-RPC with request metadata, optional server/discover then tools/list or tools/call over Streamable HTTP`
- `tools/call arguments {ticket_id} → CallToolResult with status`
- `GET /ops/{id} → 200 {state,receipt} on a separate application API`

### Database schema

```text
connector(id PK,tenant,revision,credential_ref)
tool(connector_id FK,name,schema_version,policy_id)
grant_record(id PK,subject,resource,expires_at)
operation(id PK,actor,tool_revision,request_key UNIQUE,state,receipt_ref)
```

### Low-level design and invariants

Pin reviewed tool definitions and reject schema drift until reviewed. Bind approval to actor, target, arguments and expiry. JSON-RPC request IDs correlate messages. Use a distinct stable business key for duplicate suppression across sessions.

### Queues and background work

Partition writes by downstream account. Use an outbox on approval, bounded retries for safe reads and a reconciliation queue for uncertain writes. Store only credential references in jobs.

### Authentication, authorization and security

For protected remote HTTP, validate tokens intended for this MCP server, issuer and scopes. Acquire separately scoped downstream credentials. Never forward an inbound bearer token as the connector credential. Sandbox local stdio servers.

### Tenant isolation

Maintain connector registrations, grants, secret paths and vendor account mappings per tenant. Resolve destination account from trusted policy and reauthorize every tool invocation.

### Caching and invalidation

Cache reviewed schemas by server, revision, principal scope and policy epoch. Invalidate on tool-list changes or entitlement updates. Recheck authorization on calls despite a catalog hit.

### Rate limiting and backpressure

Enforce per-client, tool and downstream-account limits. A vendor allowance of 600 calls/minute means 10 calls/s sustained. Queue or reject excess before invoking the connector.

### Fault tolerance and recovery

Use a breaker per vendor. Map malformed protocol requests to protocol errors and operational tool failures to sanitized tool results when applicable. Reconcile ambiguous commits before retry.

### Monitoring and quality

Measure discovery changes, denied calls, p95 broker overhead, vendor errors, expired approvals and unreconciled receipts. Correlate session, request and operation IDs without logging tokens.

### Scalability and capacity

Separate durable business operations from stateless connector workers. Modern MCP HTTP does not use a protocol session ID. At 95 calls/s and a 20% share to a 10 calls/s vendor, the backlog grows by 9/s during saturation. Enforce admission or raise quota.

### Cost optimization

Filter the advertised tool set to reduce model context and cache stable schemas. Batch permitted reads only when the downstream service supports per-object authorization.

### Technology choices and alternatives

MCP supplies interoperable discovery and invocation. Plain REST remains useful for the operator API and deterministic clients. A broker centralizes controls but adds an availability dependency. Approvals and the operation ledger are platform decisions.

### Failure drill and acceptance test

A ten-minute vendor slowdown creates a 9 calls/s deficit. Without admission control 5,400 calls accumulate. After normal traffic drops to 4/s, a 10/s connector clears that backlog in 900 seconds. Reject expired work and prioritize pending receipts over new writes.

### Interviewer follow-ups

**6.1 Can a legacy MCP session ID or modern request ID authorize a call?**

No. Authenticate protected requests independently and bind any session to its authorized context. Do not grant access based only on knowledge of a routing identifier.

**6.2 How would you wrap a mainframe that lacks idempotency keys?**

Serialize commands per record, maintain an intent ledger and reconcile against authoritative transaction history. If the outcome remains unknown, require manual resolution before another attempt.

**6.3 What happens if a server adds a dangerous parameter?**

Detect definition drift, suspend the affected capability and compare schemas with the reviewed revision. Require policy review and new approval for materially changed actions.

**Engineering references** · [MCP authorization](https://modelcontextprotocol.io/specification/latest/basic/authorization) · [MCP security](https://modelcontextprotocol.io/specification/latest/basic/security_best_practices) · [Transactional outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html)

---

<a id="case7"></a>

## 7. AI document processing system

**Design brief and functional requirements**

Ingest PDFs and scans, extract structured invoice fields and line items, retain page evidence, route uncertainty to reviewers and export verified records to accounting.

**Non-functional requirements**

p95 upload acknowledgment under 600 ms after object upload. Complete 99.9% of eligible automated jobs within five minutes excluding explicitly recorded human review time. Monitor review age independently.

**Workload and reliability**

- 90,000 documents per day → 1.042 per second on average.
- 6/s at peak × 45 s mean lifetime → 270 in flight.
- 99.9% objective → up to 2,700 failed eligible documents over 30 days at the assumed volume.

### High-level architecture

```mermaid
flowchart LR
    A["Upload client"]
    B["Intake service"]
    C["Quarantine scan"]
    D["Page splitter"]
    E["OCR queue"]
    F["Field extractor"]
    G["Rule validator"]
    H["ERP exporter"]
    A --> B --> C --> D
    E --> F --> G --> H
    D -->|page jobs| E
```

[Editable Mermaid source](design_lab/case-07.mmd)

**Component responsibilities and data flow**

Client uploads to a short-lived object target. Intake verifies object identity and checksum. Scanner isolates unsafe files. Splitter schedules pages. OCR supplies text and coordinates. Extraction returns typed fields. Business rules route exceptions to a human before posting.

### API contracts

- `POST /v1/uploads {type,size} → 201 {upload_id,url}`
- `POST /v1/documents {upload_id} → 202 {job_id}`
- `PATCH /v1/documents/{id}/review with If-Match → 200 {revision,state}`

### Database schema

```text
document(id PK,object_version,digest,state,revision)
page(doc_id FK,page_no,ocr_ref,PK(doc_id,page_no))
field(doc_id FK,revision,path,value_ref,page_no,box,confidence)
posting(doc_id FK,revision,erp_ref,state)
```

### Low-level design and invariants

Use uploaded → scanned → extracting → validating → review or approved → posted. Join page completions by expected page count. Store amounts as decimal values or minor units. Check currency, subtotal, tax and supplier against trusted records.

### Queues and background work

Queue by page count and predicted OCR cost. Deduplicate by document revision and page. Retry transient OCR failures per page. Quarantine malformed jobs and maintain a separate human-review queue.

### Authentication, authorization and security

Restrict upload URLs to a single destination and expiry. Enforce independent byte and page limits, validate file types, isolate parsing and prevent generated fields from selecting a bank account.

### Tenant isolation

Separate tenant object prefixes, encryption permissions, extraction results and review queues. Never deduplicate private documents across tenants using a public lookup.

### Caching and invalidation

Cache OCR by tenant, object digest and OCR version. Reuse extraction only under the same schema and model revision. Remove derived artifacts under the source retention policy.

### Rate limiting and backpressure

Limit bytes, decompressed content, page count, concurrent uploads and daily processed pages. Use weighted admission so one large scan cannot block many short documents.

### Fault tolerance and recovery

Retry from the failed page. Require a unique posting key and reconcile ERP receipts on timeout. Keep manual review available when extraction confidence or validation is insufficient.

### Monitoring and quality

Track page queue age, OCR confidence by language, monetary field accuracy, duplicate postings, review backlog and time to verified export. Audit corrections for systematic errors.

### Scalability and capacity

At eight pages per document the peak is 48 pages/s. A measured worker handling two pages/s needs 24 busy workers or 35 at 70% utilization. Size review staff from exceptions separately.

### Cost optimization

Extract embedded text before paying for OCR. Use templates for stable suppliers and send only uncertain regions to expensive models. Validate savings against monetary error rates.

### Technology choices and alternatives

Object storage handles large immutable inputs and PostgreSQL supports revisioned review. A managed OCR service reduces setup. Self-hosted OCR can meet local processing constraints with extra quality and capacity work.

### Failure drill and acceptance test

A 400-page file arrives behind routine invoices. At two pages/s a single dedicated worker needs 200 seconds for OCR alone. Split pages with a bounded fan-out, reserve short-job capacity and verify the join never publishes a partial invoice.

### Interviewer follow-ups

**7.1 The same invoice arrives as a scan and a PDF. Will a digest catch it?**

The bytes differ. Use a tenant-specific business key such as supplier, invoice number and date, compare totals and route ambiguous matches for review before posting.

**7.2 How do you choose a confidence threshold?**

Calibrate against labeled documents by field and vendor. Optimize expected cost of wrong approvals and review. Keep independent hard checks for payment-critical fields.

**7.3 Two reviewers disagree while editing the same record. What happens?**

Require the revision in If-Match. Reject the stale update with 412, present the changed fields and retain both review attempts in the audit history.

**Engineering references** · [Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) · [LLM risks](https://genai.owasp.org/llm-top-10/) · [Transactional outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html)

---

<a id="case8"></a>

## 8. Voice AI assistant

**Design brief and functional requirements**

Provide live two-way voice, partial captions, interruption, spoken replies, authenticated account actions and warm transfer. Support a text fallback and user-controlled recording preferences.

**Non-functional requirements**

p95 end-of-speech to first playable audio under 1.2 s for simple turns and p95 interruption cutoff under 200 ms at the client. Track calls established and completed without platform failure.

**Workload and reliability**

- 180,000 calls per day → 2.083 per second on average.
- 8/s at peak × 240 s mean lifetime → 1,920 in flight.
- 99.95% objective → up to 2,700 failed eligible calls over 30 days at the assumed volume.

### High-level architecture

```mermaid
flowchart LR
    A["Voice client"]
    B["Media edge"]
    C["Streaming ASR"]
    D["Dialogue engine"]
    E["Speech synth"]
    F["Playback gate"]
    G["Turn events"]
    H["Quality worker"]
    A --> B --> C --> D
    E --> F --> G --> H
    D -->|phrases| E
```

[Editable Mermaid source](design_lab/case-08.mmd)

**Component responsibilities and data flow**

WebRTC edge manages jitter and audio transport. ASR produces partial and final transcripts. Dialogue engine commits final turns, validates permitted actions and streams short phrases to synthesis. Playback gate sends audio back to the client and rejects outdated turn IDs.

### API contracts

- `POST /v1/calls {locale} → 201 {call_id,signaling_url}`
- `WebRTC audio plus signaling events {turn_id,seq,type}`
- `POST /v1/calls/{id}/transfer {reason_code} → 202 {handoff_id}`

### Database schema

```text
call_session(id PK,subject,region,consent,state)
turn(call_id FK,epoch,final_text_ref,state,PK(call_id,epoch))
audio_event(call_id FK,epoch,seq,kind,at)
handoff(id PK,call_id FK,status)
```

### Low-level design and invariants

Increment the turn epoch when speech interrupts playback. Cancel old synthesis and model generation, discard late frames and flush the client buffer. Only a confirmed final transcript can initiate a consequential operation.

### Queues and background work

Keep live frames off a general work queue. Use short bounded jitter buffers and backpressure. Publish permitted turn summaries and quality metrics asynchronously. Transfer jobs carry minimal verified context.

### Authentication, authorization and security

Issue short-lived session credentials, protect media transport and require additional identity checks for account changes. A voice match alone cannot authorize sensitive actions. Honor consent and retention choices.

### Tenant isolation

Route media to approved regions and partition call state by customer organization. Restrict recordings to assigned roles with separate encryption access.

### Caching and invalidation

Cache approved generic audio by locale, voice and script version. Never reuse personalized audio between callers. Keep only the active session context in fast storage.

### Rate limiting and backpressure

Limit concurrent calls by account and region, enforce maximum silence and session durations, and cap speech synthesis seconds per minute of active use.

### Fault tolerance and recovery

If synthesis fails, show text or connect to a human. If ASR confidence is low, request clarification. On media reconnection restore the last committed turn and recheck pending actions.

### Monitoring and quality

Allocate 250 ms endpoint detection, 180 ms ASR finalization, 350 ms model start, 220 ms synthesis and 200 ms transport/playout. Measure the joint p95 directly. Track interruption lag and transcript corrections.

### Scalability and capacity

At 1,920 active calls and 24 kbit/s in each direction, payload traffic is about 92.16 Mbit/s before protocol overhead. Scale media nodes by active streams and speech workers by talking time.

### Cost optimization

Use silence detection, short responses and cached greetings. Balance aggressive endpoint detection against interruptions of slow speakers. Measure cost per successfully resolved call.

### Technology choices and alternatives

WebRTC provides real-time media transport and congestion handling. A WebSocket audio bridge is simpler for some telephony gateways but needs more playout logic. Cascaded speech components improve auditability at the cost of extra stages.

### Failure drill and acceptance test

A 300 ms delay hits synthesis. The nominal 1.2-second budget becomes 1.5 seconds. Measure whether earlier phrase boundaries improve the joint tail. During interruption, inject old audio frames and verify the playback epoch drops them.

### Interviewer follow-ups

**8.1 What if a user interrupts just after confirming a payment?**

Cancel speech and pending generation immediately. Check the separate payment ledger. A spoken interruption does not roll back a committed operation. Report the verified state on the next turn.

**8.2 How do you lower latency without acting on unstable words?**

Use partial text for cancellable read-only lookups and prewarming. Wait for stable intent and explicit confirmation before a write. Compare wasted lookups against time saved.

**8.3 How do you evaluate accents and noisy calls?**

Measure word error rate, task completion, clarification count and handoff rate by consented language and noise slices. Review errors on names and numeric fields separately.

**Engineering references** · [Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) · [WebRTC](https://www.w3.org/TR/webrtc/) · [OpenTelemetry signals](https://opentelemetry.io/docs/concepts/signals/)

---

<a id="case9"></a>

## 9. AI coding assistant

**Design brief and functional requirements**

Provide inline completions, repository Q&A and reviewable patches inside an IDE. Respect repository permissions and unsaved edits. Require explicit approval before applying code or running tests.

**Non-functional requirements**

p95 first suggestion under 700 ms for short completions and p95 patch preview under 15 s. Exclude intentionally cancelled edits from availability and report their rate separately.

**Workload and reliability**

- 12,000,000 completion requests per day → 138.889 per second on average.
- 500/s at peak × 0.8 s mean lifetime → 400 in flight.
- 99.9% objective → up to 360,000 failed eligible completion requests over 30 days at the assumed volume.

### High-level architecture

```mermaid
flowchart LR
    A["IDE extension"]
    B["Request gateway"]
    C["Context packer"]
    D["Code model"]
    E["Git events"]
    F["Index queue"]
    G["Symbol index"]
    H["Freshness check"]
    A --> B --> C --> D
    E --> F --> G --> H
    G -->|symbols| C
```

[Editable Mermaid source](design_lab/case-09.mmd)

**Component responsibilities and data flow**

Extension debounces edits and sends a buffer revision, permitted prefix and suffix. Gateway authenticates repository access. Packer combines local changes with symbol references from the current commit. Model returns a suggestion tagged with the original buffer revision.

### API contracts

- `POST /v1/completions {repo_id,commit,buffer_rev,cursor,context} → 200 {suggestion,buffer_rev}`
- `POST /v1/patches {repo_id,base_sha,task} → 202 {patch_id}`
- `GET /v1/patches/{id} → 200 {diff,checks}`

### Database schema

```text
repository(id PK,installation_id,acl_epoch)
snapshot(repo_id FK,commit_id,index_version,state)
symbol(repo_id FK,commit_id,path,span,content_ref)
patch(id PK,base_sha,diff_ref,validation_state)
```

### Low-level design and invariants

Bind completions to document revision and cursor. Discard stale results rather than replacing newer edits. For patches, require a matching base commit, explicit diff review and a separately authorized isolated test job.

### Queues and background work

Consume verified Git events, coalesce superseded commits and rebuild changed symbols plus affected references. Use a low-latency lane for completion and a separate pool for patch generation and test runs.

### Authentication, authorization and security

Authenticate the user and installed repository integration. Recheck file access, exclude secret-bearing paths and scan context before egress. Run approved tests in disposable environments without inherited credentials.

### Tenant isolation

Partition indexes and caches by organization, repository and visibility scope. A fork or private module does not inherit the parent’s data permissions automatically.

### Caching and invalidation

Reuse immutable symbol results by commit, parser and ACL epoch. Keep unsaved buffers ephemeral. Cache common model prefixes only inside the permitted boundary.

### Rate limiting and backpressure

One active completion per editor buffer. Cancel older requests on typing and throttle by user and organization tokens. Keep patch workloads out of the completion budget.

### Fault tolerance and recovery

When indexing lags, use authorized local context with a freshness warning. If model access fails, return no suggestion without blocking the editor. Never apply a patch to a changed base automatically.

### Monitoring and quality

Track first suggestion latency, stale response rate, accepted characters, retained edits after review, unsafe suggestions, test pass rate and cost per retained edit.

### Scalability and capacity

At 500 requests/s with 1,200 input tokens each, prefill demand reaches 600,000 tokens/s. If debouncing removes 40% before dispatch, the prefix workload falls to 360,000 tokens/s.

### Cost optimization

Use a compact fill-in-the-middle model for inline work. Spend larger reasoning budgets on requested patches. Measure acceptance and defect rates together to avoid optimizing for long suggestions.

### Technology choices and alternatives

Incremental syntax parsing and a symbol index improve exact code navigation. Embeddings help semantic questions. A purely local model improves data locality but may reduce capability on constrained laptops.

### Failure drill and acceptance test

During a force-push the index still points at the old branch. Revoke stale visibility and return local-only suggestions. Test concurrent users with different repository rights. A stale completion must never overwrite a newly edited buffer.

### Interviewer follow-ups

**9.1 What if an internal dependency is referenced but inaccessible?**

Do not retrieve its private source. Use only authorized interfaces or documentation and identify missing context. Recheck transitive references under the same user identity.

**9.2 How would you evaluate generated patches without leaking benchmark solutions?**

Hold out repositories or future commits, recreate the pre-change tree, remove solution artifacts and run independent tests. Review patch scope and maintainability alongside pass rates.

**9.3 Why do users report lag when the model server is fast?**

Trace edit debounce, network, context lookup, queue wait, first token and final rendering using a request ID. Inspect wasted completions and stale IDE updates before adding GPUs.

**Engineering references** · [Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) · [LLM risks](https://genai.owasp.org/llm-top-10/) · [OpenSearch hybrid search](https://docs.opensearch.org/latest/vector-search/ai-search/hybrid-search/index/)

---

<a id="case10"></a>

## 10. AI recommendation engine

**Design brief and functional requirements**

Rank personalized items, handle new users and items, enforce inventory and eligibility, explain recommendations with verified attributes and collect feedback. Keep generative enrichment outside the critical ranking path.

**Non-functional requirements**

p95 feed under 200 ms and p99 under 400 ms. Propagate stock exclusions within 30 s and revalidate purchase eligibility at checkout. Track empty feeds and stale exposure.

**Workload and reliability**

- 30,000,000 feed requests per day → 347.222 per second on average.
- 1100/s at peak × 0.12 s mean lifetime → 132 in flight.
- 99.95% objective → up to 450,000 failed eligible feed requests over 30 days at the assumed volume.

### High-level architecture

```mermaid
flowchart LR
    A["Feed client"]
    B["Candidate API"]
    C["Feature join"]
    D["Rank and filter"]
    E["Event stream"]
    F["Feature jobs"]
    G["Online store"]
    H["Drift monitor"]
    A --> B --> C --> D
    E --> F --> G --> H
    G -->|features| C
```

[Editable Mermaid source](design_lab/case-10.mmd)

**Component responsibilities and data flow**

Candidate API unions collaborative, semantic and trending items. Feature join reads a point-in-time user profile and item vectors. Ranker scores candidates and applies eligibility and diversity rules. Client logs impressions and delayed outcomes.

### API contracts

- `POST /v1/feed {surface,cursor,limit} → 200 {request_id,items,next_cursor}`
- `POST /v1/events {event_id,request_id,item_id,type,occurred_at} → 202`
- `GET /v1/items/{id}/reason → 200 {reason_code}`

### Database schema

```text
item(id PK,catalog,availability,version)
impression(request_id,item_id,rank,model_version,PK(request_id,item_id))
interaction(event_id PK,request_id,item_id,kind,event_time)
feature(entity_id,as_of,version,values_ref)
```

### Low-level design and invariants

Merge up to 500 candidates, deduplicate by item, filter eligibility and score the best 100 with richer features. Log exposure before attributing clicks. Build offline examples only from features available at impression time.

### Queues and background work

Use a replayable event stream keyed by tenant and pseudonymous user. Deduplicate event IDs, handle late arrivals with watermarks and recompute affected windows. Refresh item embeddings and verified descriptions asynchronously.

### Authentication, authorization and security

Validate session and event ownership, respect personalization choices and use trusted catalog eligibility. Prevent user-supplied metadata from becoming unchecked claims in generated explanations.

### Tenant isolation

Maintain separate merchant catalogs, event namespaces and feature stores or enforced partitions. Never join pseudonymous users across merchants without explicit approved purpose.

### Caching and invalidation

Cache popular candidate lists by region and catalog version. Cache profile features briefly, then filter current stock and consent before serving. Freeze model revision for pagination.

### Rate limiting and backpressure

Set per-device and tenant request budgets and cap candidate counts. Protect event ingestion separately from online scoring. Deduplicate render-generated retries.

### Fault tolerance and recovery

If the personal feature store fails, return eligible trending items. If inventory is unavailable, suppress affected categories. Never block feed retrieval on generative explanations.

### Monitoring and quality

Track p99, feature age, conversion per impression, coverage, subgroup exposure, negative feedback and seven-day retention. Use randomized experiments with predefined safety metrics.

### Scalability and capacity

At 1,100 feeds/s and 500 candidates, the first stage handles 550,000 item comparisons/s. A 100-item second stage scores 110,000 items/s. Batch feature reads and partition hot catalogs.

### Cost optimization

Precompute embeddings and item summaries in batches. Rank using a compact model, generate explanations only on demand and measure incremental conversion against serving cost.

### Technology choices and alternatives

Kafka supports multiple consumers and replay for feature recomputation. Redis offers fast profile reads. A relational query can serve a smaller catalog. A two-stage ranker trades candidate recall against scoring latency.

### Failure drill and acceptance test

A recommendation feature store slows from 25 ms to 250 ms. A 200 ms response target is impossible if the handler waits. Trigger a bounded fallback before the deadline and compare eligible feed coverage, out-of-stock exposure and conversion.

### Interviewer follow-ups

**10.1 Why can click-through rate improve while retention drops?**

Click-heavy ranking may overexpose sensational or repetitive items. Compare longer-term outcomes, diversity and hides in randomized cohorts. Add guardrails before increasing exposure.

**10.2 How do you handle cold starts?**

Blend consented onboarding preferences with regional popularity and content similarity. Reserve a controlled exploration share for new items and monitor exposure and quality separately.

**10.3 Why does offline ranking beat production by a large margin?**

Investigate future information in features, missing impression negatives and stale online transformations. Replay time-correct examples and compare offline and online features for the same request IDs.

**Engineering references** · [Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) · [Kafka design](https://kafka.apache.org/documentation/#design) · [OpenTelemetry signals](https://opentelemetry.io/docs/concepts/signals/)

---

<a id="case11"></a>

## 11. AI workflow automation platform

**Design brief and functional requirements**

Let teams publish versioned workflows with model steps, approved connectors, branching, timers and human approvals. Support schedules, cancellation, retries and replay with an audit trail.

**Non-functional requirements**

p95 durable start under 500 ms and p95 runnable-step dispatch under 3 s. Count workflows waiting on humans separately from runnable backlog. Require a receipt for every committed external effect.

**Workload and reliability**

- 500,000 workflow starts per day → 5.787 per second on average.
- 35/s at peak × 600 s mean lifetime → 21,000 in flight.
- 99.95% objective → up to 7,500 failed eligible workflow starts over 30 days at the assumed volume.

### High-level architecture

```mermaid
flowchart LR
    A["Builder UI"]
    B["Definition API"]
    C["Graph compiler"]
    D["Workflow engine"]
    E["Task queues"]
    F["Scoped worker"]
    G["Connector"]
    H["Receipt store"]
    A --> B --> C --> D
    E --> F --> G --> H
    D -->|steps| E
```

[Editable Mermaid source](design_lab/case-11.mmd)

**Component responsibilities and data flow**

Publisher validates a typed workflow and signs an immutable revision. Engine starts a run from a trigger, evaluates dependencies and timers, and dispatches activities. Workers validate model output before invoking connectors. Results and receipts unblock downstream steps.

### API contracts

- `POST /v1/workflows/{id}/versions {graph} → 201 {version}`
- `POST /v1/runs {version,trigger_id,input_ref} → 202 {run_id}`
- `POST /v1/runs/{id}/decisions {step_id,revision,decision} → 202`

### Database schema

```text
definition(id,version,graph_ref,PK(id,version))
run(id PK,definition_id,version,trigger_id UNIQUE,state)
step(run_id FK,node_id,iteration,state,attempt,receipt_ref)
decision(id PK,step_ref,reviewer,revision,expires_at)
```

### Low-level design and invariants

Compile a DAG with bounded loop constructs. Pin versions per run. Keep nondeterministic model and network calls in recorded activities. A logical step ID includes iteration but excludes retry number so effect retries reuse the same business key.

### Queues and background work

Use durable timers for long waits and task queues by connector class. Back off transient failures, stop on validation errors and quarantine poison events. Record compensation as a new explicit operation.

### Authentication, authorization and security

Separate builder, publisher, executor and approver permissions. Recheck live access on restart and approval. Bind tool capabilities to immutable workflow definitions and isolate arbitrary input from credentials.

### Tenant isolation

Partition trigger IDs, task routing and credential references by tenant. Restrict workers to assigned connector identities. Never trust the workflow author to supply a different tenant key.

### Caching and invalidation

Cache compiled definitions by immutable version. Reuse only pure transformations with identical approved inputs. Never serve cached approval decisions or assume cached external effects occurred.

### Rate limiting and backpressure

Limit concurrent active tasks, loop depth, model spend and external actions per run. Use weighted fair scheduling across tenants and an independent emergency stop.

### Fault tolerance and recovery

On worker failure, replay recorded workflow events and reconcile ambiguous side effects. A compensation may fail and needs its own retry and escalation policy. Retain the original receipt.

### Monitoring and quality

Observe runnable queue age, stuck approvals, retries, expired leases, compensation failures, duplicate effects and model spend per successful workflow. Alert on silent timer backlog.

### Scalability and capacity

At a ten-minute mean lifetime there are 21,000 open runs, many idle. With six two-second activities per run, steady execution needs about 420 busy activity slots at peak. Scale workers by runnable load.

### Cost optimization

Persist sleeping workflows rather than holding threads. Use deterministic rules for known branches and models only for ambiguous classification. Cap repeated inference on replay.

### Technology choices and alternatives

Temporal supports durable histories, timers and recovery. A database plus queue is easier for short fixed jobs but requires custom replay semantics. LangGraph can coordinate a model activity within a broader workflow.

### Failure drill and acceptance test

A retry arrives after an approval expires. Replay a worker crash after intent persistence and before execution. Confirm that an uncommitted action needs fresh approval, while an already committed one reconciles to its existing receipt.

### Interviewer follow-ups

**11.1 Can you promise exactly-once delivery to every external API?**

A network timeout can hide a committed write. Use at-least-once dispatch with idempotent receivers or reconciliation. Where neither exists, stop uncertain retries and escalate.

**11.2 How do you deploy a new workflow while old approvals are pending?**

Keep existing runs on compatible workers pinned to the original semantics. Validate migration against replayed histories and seek new approval if the proposed effect changes.

**11.3 A manager approved a purchase yesterday but lost authority today. What happens?**

Recheck the approval policy at execution and invalidate grants that require current authority. Route to a valid reviewer and keep the historical decision for audit.

**Engineering references** · [LLM risks](https://genai.owasp.org/llm-top-10/) · [Temporal workflows](https://docs.temporal.io/workflows) · [Transactional outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html)

---

<a id="case12"></a>

## 12. LLM inference platform

**Design brief and functional requirements**

Offer versioned chat generation, streaming, batching, quotas, routing, cancellation and usage accounting for shared GPU pools. Support online and batch workloads with separate service classes.

**Non-functional requirements**

For prompts up to 2,000 tokens, p95 first token under 900 ms and p95 inter-token gap under 80 ms. Count failed and truncated responses separately from HTTP acceptance. Measure batch turnaround against a separate deadline.

**Workload and reliability**

- 3,600,000 generations per day → 41.667 per second on average.
- 150/s at peak × 8 s mean lifetime → 1,200 in flight.
- 99.95% objective → up to 54,000 failed eligible generations over 30 days at the assumed volume.

### High-level architecture

```mermaid
flowchart LR
    A["API clients"]
    B["Admission gate"]
    C["Model router"]
    D["GPU engine"]
    E["Batch jobs"]
    F["Priority queue"]
    G["Pool scheduler"]
    H["Capacity monitor"]
    A --> B --> C --> D
    E --> F --> G --> H
    G -->|placement| C
```

[Editable Mermaid source](design_lab/case-12.mmd)

**Component responsibilities and data flow**

Gateway validates model permissions and tokenizes under the selected revision. Admission estimates input and output resource needs. Router selects a warm compatible replica. The engine schedules prefill and decoding, streams chunks and reports final usage.

### API contracts

- `POST /v1/generations {model,messages,max_output,stream} → 200 SSE or JSON`
- `POST /v1/batches {manifest_ref,deadline} → 202 {batch_id}`
- `DELETE /v1/generations/{id} → 202`

### Database schema

```text
deployment(id PK,model_revision,tokenizer,precision,region)
request(id PK,tenant,revision,state,reserved_tokens)
usage(request_id FK,attempt,input_tokens,output_tokens,PK(request_id,attempt))
batch(id PK,manifest_ref,deadline)
```

### Low-level design and invariants

Track queued → admitted → prefill → decoding → completed or cancelled. Reserve estimated KV space before admission and release blocks on termination. Persist logical request and physical attempt IDs to distinguish retries from billable work.

### Queues and background work

Separate interactive and batch queues with bounded waiting and cancellation propagation. Split batch manifests into resumable items. Prewarm approved replicas before directing live traffic to a new revision.

### Authentication, authorization and security

Use workload identity and model-specific scopes. Verify model and tokenizer provenance, restrict remote code, protect inference endpoints and record usage without raw prompt bodies by default.

### Tenant isolation

Enforce tenant-specific budgets and restrict shared prefix reuse to approved trust domains. Assign dedicated capacity for strict isolation or residency requirements.

### Caching and invalidation

Reuse exact token prefixes only when model, adapter, tokenizer, template and authorization domain match. Measure hit tokens and cache eviction instead of counting request hits alone.

### Rate limiting and backpressure

Use request, token and concurrent-sequence limits per tenant and model. Bound waiting queues and return 429 with Retry-After on quota exhaustion. Reject unsupported context lengths before allocating GPU memory.

### Fault tolerance and recovery

Drain unhealthy replicas, reserve spare capacity and retry before visible output only within deadline. Never silently switch to an unapproved model. Mark interrupted streams and release abandoned allocations.

### Monitoring and quality

Track TTFT, prefill tokens/s, decode tokens/s, KV occupancy, preemption, queue delay, GPU memory and cost per successful thousand tokens by prompt-length bucket.

### Scalability and capacity

At 1,000 input and 200 output tokens per request, peak demand is 150,000 prefill and 30,000 decode tokens/s. If a replica sustains 1,500 decode tokens/s on this mix, 70% utilization implies 29 replicas before redundancy. Verify simultaneous prefill and memory constraints.

### Cost optimization

Benchmark quantization against task quality and tail latency, consolidate low-volume models and use spare capacity for interruptible jobs. Include idle warm capacity and failed retries in cost.

### Technology choices and alternatives

vLLM provides continuous batching and paged KV management. SGLang is a candidate for prefix-heavy traffic. Kubernetes manages replicas, but scheduling decisions inside a model batch belong to the inference engine. A managed API avoids GPU operations at the cost of less control.

### Failure drill and acceptance test

A warm replica pool has 30 replicas when 10 fail. At the illustrative safe target of 1,050 decode tokens/s per replica, 20 survivors serve only 21,000 tokens/s. Shed 9,000 tokens/s of lower-priority demand or activate reserved capacity before the queue grows.

### Interviewer follow-ups

**12.1 Can 30 replicas safely host 1,200 simultaneous full-length sequences if each has 18 GiB free for KV and each sequence consumes 512 MiB?**

Each replica has room for at most 36 sequences before fragmentation, so the fleet holds 1,080. At least 34 replicas are needed for memory alone. Validate headroom, scheduling skew, prefill and decode throughput separately. If only two of three equal zones can be relied on, at least 17 replicas per zone are needed at that theoretical limit.

**12.2 The GPU is busy but first-token time is getting worse. What do you inspect?**

Split queue delay from prefill. Inspect long prompt bursts, preemptions and available cache blocks. Test chunked prefill, request-size lanes or additional warm replicas against a fixed arrival trace.

**12.3 How much spare capacity survives the loss of one of three equal zones?**

If 29 replicas must remain available and each zone has the same count, place 15 per zone. Losing one leaves 30. Validate networking, routing and actual mixed-load throughput during the exercise.

**Engineering references** · [vLLM metrics](https://docs.vllm.ai/en/latest/design/metrics/) · [Kubernetes autoscaling](https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/) · [OpenTelemetry signals](https://opentelemetry.io/docs/concepts/signals/)

---

<a id="case13"></a>

## 13. Enterprise AI knowledge assistant

**Design brief and functional requirements**

Federate documents, directory expertise, project updates and live operational facts. Resolve entities across systems, show evidence and owners, flag stale sources and let employees follow approved changes.

**Non-functional requirements**

p95 first evidence under 3 s and final answer under 15 s. Show authoritative operational status within 60 s of change or mark it unavailable. Track conflicting-source and access-denial rates.

**Workload and reliability**

- 700,000 questions per day → 8.102 per second on average.
- 45/s at peak × 7 s mean lifetime → 315 in flight.
- 99.9% objective → up to 21,000 failed eligible questions over 30 days at the assumed volume.

### High-level architecture

```mermaid
flowchart LR
    A["Employee hub"]
    B["Intent router"]
    C["Federated search"]
    D["Evidence composer"]
    E["Change feeds"]
    F["Entity resolver"]
    G["Knowledge graph"]
    H["Owner review"]
    A --> B --> C --> D
    E --> F --> G --> H
    G -->|relations| C
```

[Editable Mermaid source](design_lab/case-13.mmd)

**Component responsibilities and data flow**

Router separates policy, person and live-status questions. Federated search executes permitted text, graph and live API reads under one deadline. Composer ranks evidence by authority, freshness and permission. Owners review uncertain entity merges and disputed facts.

### API contracts

- `POST /v1/knowledge/ask {query,as_of} → 200 {claims,sources,freshness}`
- `GET /v1/entities/{id} → 200 scoped facts`
- `POST /v1/follows {entity_id} → 201 {subscription_id}`

### Database schema

```text
entity(id PK,type,canonical_ref,owner_id)
fact(id PK,entity_id FK,relation,target,source_id,valid_from,valid_to,acl_ref)
source(id PK,authority,revision)
subscription(id PK,user_id,entity_id)
```

### Low-level design and invariants

Maintain source-qualified facts with effective dates and ingestion times. Resolve authoritative identifiers before fuzzy matches. Limit traversal depth and enforce access on each node, edge and excerpt. Never expose hidden relationship counts.

### Queues and background work

Connectors publish ordered changes and tombstones. Resolve identities, refresh projections and route uncertain merges to owners. Before sending alerts, re-evaluate the subscriber’s current access and source freshness.

### Authentication, authorization and security

Use enterprise SSO and delegated access for live systems. Filter source fields and only expose approved directory profiles. Validate that every assertion is supported by visible evidence.

### Tenant isolation

Scope entity identifiers by organization and source system. Respect project boundaries within an organization. Prevent privileged graph paths from influencing unauthorized answers.

### Caching and invalidation

Cache stable entity IDs and policy facts by entitlement revision. Bypass caches for live status when freshness is uncertain. Show timestamps for stale evidence or withhold the affected claim.

### Rate limiting and backpressure

Bound graph depth, returned neighbors and concurrent connector calls. Use a per-source breaker and leave time for synthesis. Prioritize authoritative live reads over speculative graph expansion.

### Fault tolerance and recovery

When the ticketing API is unavailable, answer stable documentation questions and explicitly mark live status unknown. Preserve independent claims and route source conflicts to accountable owners.

### Monitoring and quality

Track connector lag, unresolved entity rate, evidence age, permission-filtered claims, factual support and usefulness by query class. Review frequent disputes by source owner.

### Scalability and capacity

If 40% of 45 questions/s fan out to four sources and the rest hit one, mean peak connector load is 99 calls/s. Budget by individual connector because requests are rarely balanced.

### Cost optimization

Use deterministic directory lookup and live status APIs when possible. Run broad graph traversal and multi-document synthesis only for cross-source questions. Measure cost per verified claim.

### Technology choices and alternatives

OpenSearch handles broad text lookup and a relational edge table supports shallow joins. A graph database becomes useful for frequent multi-hop traversal. Live connectors trade source freshness against variable latency.

### Failure drill and acceptance test

A connector claims the last sync succeeded but its source watermark is four hours old. Show the actual as-of time. Disable claims about current incident status and verify users still receive permitted stable policy content without any invented live facts.

### Interviewer follow-ups

**13.1 How does this differ from an enterprise RAG chatbot?**

The RAG case centers on retrieving and citing approved documents. Here the system must reconcile entities, time-dependent facts, relationship permissions and live systems. Some questions need a direct authoritative lookup without generation.

**13.2 A graph says two people are the same because they share a name. What would you do?**

Require verified source identifiers for automatic joins. Route ambiguous matches to review, record reversible merge history and rebuild affected facts and alerts after a split.

**13.3 A restricted project exists behind a public team node. Can the assistant mention it?**

No, unless the requester has permission for that fact. Check edge visibility during traversal and remove derived hints, counts and notification previews that would reveal restricted relationships.

**Engineering references** · [Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) · [RAG security](https://cheatsheetseries.owasp.org/cheatsheets/RAG_Security_Cheat_Sheet.html) · [OpenTelemetry signals](https://opentelemetry.io/docs/concepts/signals/)

---

<a id="case14"></a>

## 14. AI-powered ticket management system

**Design brief and functional requirements**

Ingest email, chat and webhook tickets, classify priority and intent, suggest duplicates, route to teams, draft replies and track SLA risk. Preserve human overrides and keep an independent escalation path.

**Non-functional requirements**

p95 durable intake under 300 ms and p95 usable routing decision within 10 s. Start the SLA clock at original receipt. Never wait for a model before escalating rule-defined emergencies.

**Workload and reliability**

- 240,000 tickets per day → 2.778 per second on average.
- 30/s at peak × 4 s mean lifetime → 120 in flight.
- 99.95% objective → up to 3,600 failed eligible tickets over 30 days at the assumed volume.

### High-level architecture

```mermaid
flowchart LR
    A["Channel adapters"]
    B["Ticket intake"]
    C["Rules engine"]
    D["Urgent desk"]
    E["Event queue"]
    F["AI classifier"]
    G["Assignment gate"]
    H["Team inbox"]
    A --> B --> C --> D
    E --> F --> G --> H
    C -->|normal lane| E
```

[Editable Mermaid source](design_lab/case-14.mmd)

**Component responsibilities and data flow**

Adapter verifies channel identity and canonicalizes messages. Intake commits a ticket and original receipt time. Rules detect known urgent signals immediately. Other tickets enter classification. Assignment gate checks confidence, workload, language, skills and manual overrides.

### API contracts

- `POST /v1/tickets {channel_event_id,text_ref} → 201 {ticket_id,received_at}`
- `PATCH /v1/tickets/{id}/assignment with If-Match → 200 {revision}`
- `POST /v1/tickets/{id}/feedback {label,reason} → 202`

### Database schema

```text
ticket(id PK,channel_event_id UNIQUE,received_at,sla_due,priority,version)
prediction(ticket_id FK,model_version,label,score)
assignment(ticket_id FK,revision,team,actor,manual_lock)
event(id PK,ticket_id FK,kind,at)
```

### Low-level design and invariants

Persist the ticket and outbox atomically. Compare the classifier’s input revision with the current ticket before assigning. Reject stale updates and honor manual locks. Keep urgency and department as separate decisions.

### Queues and background work

Partition events by tenant and ticket to preserve local order. Send SLA timers to an independent scheduler. Give urgent and aging cases dedicated capacity. Deduplicate channel redeliveries and route malformed payloads to review.

### Authentication, authorization and security

Verify webhook signatures using the channel library, check event freshness and enforce staff team permissions. Treat ticket bodies and attachments as untrusted. Redact sensitive data before external classification.

### Tenant isolation

Separate merchant queues and searchable ticket history. Do not surface duplicate candidates from inaccessible projects. Scope channel event uniqueness by tenant and channel.

### Caching and invalidation

Cache taxonomy and skill mappings by revision. Reuse classification only for unchanged text, model and taxonomy. Refresh staff availability at assignment time.

### Rate limiting and backpressure

Limit noisy senders and webhook bursts while retaining a protected escalation channel. Apply bounded per-tenant queues and shed nonessential drafting before intake.

### Fault tolerance and recovery

If inference is slow, use explicit rules and a manual triage queue. Reconcile outbox lag and retry delivery with the same event ID. Preserve original SLA timestamps through replay.

### Monitoring and quality

Measure urgent recall, misroutes, reassignment rate, oldest unassigned ticket, SLA breaches, confidence calibration and time to correct team by language and customer tier.

### Scalability and capacity

A 20-minute classifier outage at 30 tickets/s produces up to 36,000 queued tickets. With 90/s restored throughput and 30/s fresh demand, the net drain is 60/s or ten minutes. Prioritize by remaining SLA time.

### Cost optimization

Use a small classifier for common labels, reserve larger models for ambiguous drafts and evaluate false-negative cost on urgent cases. Train only from reviewed feedback.

### Technology choices and alternatives

A transactional outbox protects durable intake. Kafka supports ordered replay by ticket key. A managed work queue is simpler for one consumer group. Rules provide a predictable urgent path when model quality drifts.

### Failure drill and acceptance test

An outage ends with a 36,000-ticket backlog and only 60 tickets/s of processing. Fresh traffic consumes half, so recovery takes 20 minutes. Simulate another outage during drain and verify independent urgent timers, original receipt times and staff overrides.

### Interviewer follow-ups

**14.1 A supervisor moves a case while the classifier is running. Who wins?**

The supervisor’s versioned update wins. A stale model write fails the conditional check and may remain a suggestion. Audit the conflict and preserve the manual lock.

**14.2 Why can excellent average classification accuracy hide missed outages?**

Urgent tickets may be rare. Measure urgent recall and time to escalation independently, inspect confusion by severity and run delayed-label audits on underrepresented languages.

**14.3 Should the system automatically merge likely duplicates?**

Suggest links first. Require compatible ownership, permissions and human confirmation for sensitive merges. Keep original event histories, a reversible mapping and the earliest applicable SLA deadline.

**Engineering references** · [Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) · [Kafka design](https://kafka.apache.org/documentation/#design) · [Transactional outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html)

## Cross-cutting references

- [Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- [LLM risks](https://genai.owasp.org/llm-top-10/)
- [RAG security](https://cheatsheetseries.owasp.org/cheatsheets/RAG_Security_Cheat_Sheet.html)
- [MCP authorization](https://modelcontextprotocol.io/specification/latest/basic/authorization)
- [MCP security](https://modelcontextprotocol.io/specification/latest/basic/security_best_practices)
- [PostgreSQL row security](https://www.postgresql.org/docs/current/ddl-rowsecurity.html)
- [pgvector](https://github.com/pgvector/pgvector)
- [Temporal workflows](https://docs.temporal.io/workflows)
- [Kafka design](https://kafka.apache.org/documentation/#design)
- [vLLM metrics](https://docs.vllm.ai/en/latest/design/metrics/)
- [WebRTC](https://www.w3.org/TR/webrtc/)
- [Redis rate limiting](https://redis.io/docs/latest/develop/use-cases/rate-limiter/)
- [OpenSearch hybrid search](https://docs.opensearch.org/latest/vector-search/ai-search/hybrid-search/index/)
- [Transactional outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html)
- [Mermaid flowcharts](https://mermaid.js.org/syntax/flowchart.html)
- [Server-sent events](https://html.spec.whatwg.org/multipage/server-sent-events.html)
- [Kubernetes autoscaling](https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/)
- [OpenTelemetry signals](https://opentelemetry.io/docs/concepts/signals/)
