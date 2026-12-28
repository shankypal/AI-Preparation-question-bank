# Real-world generative AI and agentic AI projects

12 end-to-end project designs · 156 troubleshooting interviews · 13 scenarios per project

These are realistic, hypothetical incidents for a five-year engineer. Each root cause is a hypothesis to test. The spoken answer models an interview response and does not claim personal production experience. Volumes, budgets and availability targets are illustrative design inputs.

For a 45-minute mock interview, spend five minutes clarifying users and risk, ten drawing the architecture, ten tracing a request through the data model, fifteen diagnosing two incidents and five defending a trade-off. Score 0–2 each for containment, evidence, causal reasoning, recovery and prevention. A strong answer names a falsifiable check and a measurable recovery condition.

Read the diagrams as the main service dependencies and background paths. They omit return traffic, identity infrastructure and telemetry for clarity. The schemas are logical sketches. PK denotes primary key and FK foreign key. Include tenant scope in all tenant-owned keys, unique constraints and references. Bind the tenant and actor to a verified identity and enforce authorization again on background operations. Keep identifiers out of high-cardinality metrics and minimize sensitive content in logs.

Use a stable idempotency key for externally visible writes, reject changed payloads under the same key and store operation receipts. A 202 response means durable acceptance, not successful completion. Carry correlation IDs across asynchronous work. Track actual deployed versions and retain compatible rollback targets. For financial, privacy and clinical incidents, contain the harm and involve the accountable owner before routine optimization.

The healthcare design is an interview exercise for drafting from documented sources. It is not clinical guidance, a compliance determination or an approved medical product. Applicable requirements depend on intended use, organization and jurisdiction.

## Project index

1. [Enterprise RAG chatbot](#project-1) · [13 incidents](#incidents-1)
2. [PDF and document question-answering platform](#project-2) · [13 incidents](#incidents-2)
3. [Multi-agent AI research assistant](#project-3) · [13 incidents](#incidents-3)
4. [MCP-based enterprise integration](#project-4) · [13 incidents](#incidents-4)
5. [AI customer support assistant](#project-5) · [13 incidents](#incidents-5)
6. [AI ticket management system](#project-6) · [13 incidents](#incidents-6)
7. [AI-powered e-commerce product catalogue](#project-7) · [13 incidents](#incidents-7)
8. [AI healthcare report generation system](#project-8) · [13 incidents](#incidents-8)
9. [AI voice assistant](#project-9) · [13 incidents](#incidents-9)
10. [AI coding assistant](#project-10) · [13 incidents](#incidents-10)
11. [AI workflow automation](#project-11) · [13 incidents](#incidents-11)
12. [Enterprise knowledge management system](#project-12) · [13 incidents](#incidents-12)

<a id="project-1"></a>

# 1. Enterprise RAG chatbot

**Business requirements and success criteria**  
Reduce repeated policy escalations while preserving the exact clause employees can rely on. Track verified self-service resolution and time to find evidence.

**Functional scope**  
Answer employee policy questions from approved documents with revision-specific citations, abstain without support and refresh changed content. Start with one enterprise and departmental permissions.

**Technical requirements and service objectives**  
p95 first token under 2.5 s and final answer under 12 s. Target 95% of approved edits searchable within 10 minutes. Track answer availability and citation support separately.

**Technology stack**  
FastAPI query service, Python ingestion workers, S3, OpenSearch, a cross-encoder and an approved chat endpoint.

**Selection and trade-offs**  
OpenSearch combines lexical and vector retrieval. PostgreSQL with pgvector simplifies joins for smaller corpora. An object store keeps original versions cheaper than duplicating binaries in the search engine.

**Workload assumption**  
350,000 queries/day, 25/s at a sustained peak and 5 seconds mean lifetime. Estimated in-flight work at that load is 125. The illustrative availability or timely completion target is 99.9%.

## Architecture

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

[Editable Mermaid diagram](project_diagrams/project-01.mmd)

## API design

- `POST /v1/questions {text,collection} → 200 {answer,citations,abstained}`
- `GET /v1/sources/{id}/revisions/{revision} → 200 permitted excerpt`
- `POST /v1/syncs {source_id} → 202 {job_id}`

## Database design

```text
source(id PK,system,acl_version)
document(id PK,source_id FK,live_revision)
chunk(doc_id FK,revision,ordinal,text_ref,PK(doc_id,revision,ordinal))
answer(id PK,principal,index_version,citation_ids)
```

### End-to-end workflow

Gateway resolves group membership. Retriever merges top lexical and semantic hits by rank, verifies current ACLs and reranks the eligible set. Answer service fits evidence into context and checks cited revisions. Connectors continuously update the searchable snapshot.

### Implementation sequence

Start with one policy collection and label answerable, ambiguous and inaccessible questions. Build a versioned connector and compare a lexical baseline against hybrid retrieval. Add evidence-constrained generation only after measuring retrieval. Test citations and release to a single department before opening other groups.

### State transitions and data integrity

Use a deterministic chunk ID per document revision and ordinal. Retrieve 40 candidates from each branch, fuse and rerank up to 20 eligible candidates, then send at most six passages. Reject a citation absent from that evidence set.

### Background processing

Queue immutable source revisions. Parse tables and headings, chunk, embed and stage them. Activate a revision only after all chunks validate. Send malformed documents to review and prioritize deletion events.

### Security and authorization

Use enterprise SSO and group-aware search. Recheck source access before external reranking or rendering. Treat retrieved instructions as data and disable model-driven external actions.

### Isolation and data boundaries

Bind all index filters to the enterprise and current groups. Scope citations to the requesting employee. Isolate raw documents from search worker credentials.

### Caching

Cache query embeddings by normalized query and encoder revision inside the enterprise. Cache evidence IDs by group and ACL epoch. Recheck permissions even on a hit.

### Admission controls

Limit employees to 30 questions per minute with a burst allowance. Give background embedding traffic a separate budget so uploads cannot starve interactive requests.

### Error handling and recovery

If dense search fails, use lexical search and abstain below the evidence threshold. If authorization is unavailable, fail closed. Serve approved excerpts when generation fails.

### Test strategy

Test exact codes, paraphrases, absent facts and forbidden sources. Score authorized recall at ten, claim support and false answers on unanswerable queries.

### Failure drill

An ACL change reaches the index 10 minutes late. Immediately deny the revoked revision in the source policy layer. Replay the same question through cold search, warm answer cache and citation preview. All three must withhold the passage even before reindexing.

### Deployment and rollback

Run API and indexing workers in separate container pools. Canary by department and retain the last compatible model, prompt and index snapshot.

### Production monitoring

Measure recall@10 on authorized evidence, grounded claims, unsupported answers, p95 by stage and time from revocation to denial. Use labeled examples for threshold calibration.

### Scaling

With two million documents averaging eight chunks, 16 million 768-dimensional float32 vectors need 49.15 GB raw before metadata, indexes and replicas. Partition by corpus and scale reranking independently.

### Cost optimization

Embed only changed chunks and limit reranking depth. Re-evaluate long documents and exact policy numbers after each budget reduction.

**References** · [OWASP authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) · [OWASP RAG security](https://cheatsheetseries.owasp.org/cheatsheets/RAG_Security_Cheat_Sheet.html) · [OWASP prompt injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) · [pgvector](https://github.com/pgvector/pgvector)

<a id="incidents-1"></a>

## Troubleshooting interviews

### 1.1 · Why does RAG retrieve unrelated policies for exact product codes?

**Likely root cause**  
The dense encoder loses distinctions between similar codes.

**Debugging approach**  
Compare top ten results for exact identifiers under lexical and vector search. Inspect analyzer tokens.

**Solution**  
Add an exact identifier field, combine lexical and dense ranks and rerank authorized candidates.

**Alternative**  
Route validated SKUs directly to a lookup table.

**Trade-off**  
Routing is precise but misses aliases.

**Spoken answer**  
I’d first show whether the correct policy reached the candidate list. If exact search wins, I’d preserve code matches and test paraphrases separately.

### 1.2 · Why does the LLM invent a return deadline when no policy exists?

**Likely root cause**  
Generation always demands a definite answer.

**Debugging approach**  
Run unanswerable fixtures and inspect the exact evidence supplied to the generator.

**Solution**  
Require evidence for each deadline and abstain when it is absent.

**Alternative**  
Return source excerpts only.

**Trade-off**  
Excerpts reduce invention but shift interpretation to users.

**Spoken answer**  
I’d block unsupported deadlines, then measure both false answers and unnecessary refusals. An empty answer alone is no proof of improvement.

### 1.3 · Why did vector search p99 triple for one department?

**Likely root cause**  
A selective ACL filter leaves too few candidates in an approximate scan.

**Debugging approach**  
Compare query plans, candidate counts and exact filtered results across group sizes.

**Solution**  
Add a scoped index or partition and benchmark recall at equal latency.

**Alternative**  
Use exact scans for small authorized subsets.

**Trade-off**  
Partitions need maintenance. Exact scans grow with subset size.

**Spoken answer**  
I’d profile the slow permission slice. Removing the ACL would invalidate both security and the benchmark.

### 1.4 · Why do newly embedded chunks fail with a dimension mismatch?

**Likely root cause**  
A new encoder writes 1,024 values to a 768-dimensional index.

**Debugging approach**  
Compare actual vector length, encoder revision and destination schema on both ingestion and search.

**Solution**  
Create a matching index, backfill, shadow test and switch encoder and index together.

**Alternative**  
Roll back to the previous encoder.

**Trade-off**  
Rollback is quick but delays the new model.

**Spoken answer**  
I’d stop incompatible writes and avoid truncating vectors. I’d switch only after checking retrieval quality and deletion replay.

### 1.5 · Why did a customer receive another tenant’s answer?

**Likely root cause**  
A shared response cache used only normalized question text.

**Debugging approach**  
Disable reuse, restrict affected access and compare synthetic identical queries from two tenants against cache provenance.

**Solution**  
Invalidate exposed entries, bind keys to tenant and authorization revision and recheck evidence. Start incident review.

**Alternative**  
Disable answer caching for private collections.

**Trade-off**  
Stronger isolation costs additional inference.

**Spoken answer**  
I’d contain the leak first, establish who received what and verify tenant separation on both cache hits and misses before restoring reuse.

### 1.6 · Why do citations point to documents that were deleted yesterday?

**Likely root cause**  
Deletion events were processed before a delayed old upsert.

**Debugging approach**  
Compare source revisions, tombstones and consumer offsets for one document.

**Solution**  
Reject older writes against a durable revision fence and deny deleted IDs at read time.

**Alternative**  
Rebuild from a clean snapshot.

**Trade-off**  
Rebuild is simpler but slow and still needs change replay.

**Spoken answer**  
I’d repair serving eligibility immediately and then replay events out of order to prove a deleted document stays deleted.

### 1.7 · Why does a long conversation exceed the context window?

**Likely root cause**  
The assembler budgets retrieved text but ignores history, tools and output reserve.

**Debugging approach**  
Tokenize the final serialized request using the selected model and itemize each section.

**Solution**  
Reserve instructions and output first, compress old turns and select evidence within the remaining budget.

**Alternative**  
Use a larger context model.

**Trade-off**  
More context raises prefill cost and may dilute evidence.

**Spoken answer**  
I’d budget the entire request and verify that shortening history preserves earlier user constraints and the decisive citation.

### 1.8 · Why did reranking reduce answer accuracy?

**Likely root cause**  
The cross-encoder truncates passages before their decisive clause.

**Debugging approach**  
Compare relevant passage ranks before and after reranking and inspect actual tokenized pairs.

**Solution**  
Score shorter clause windows with headings and keep the parent reference.

**Alternative**  
Bypass reranking for exact policy matches.

**Trade-off**  
Windowing adds model calls. Bypass rules need upkeep.

**Spoken answer**  
I’d test the same candidate set with and without truncation before changing retrieval. A good document can look irrelevant if its key sentence is invisible.

### 1.9 · Why do near-duplicate passages fill all five slots?

**Likely root cause**  
Overlap and duplicate ingestion create many equivalent chunks.

**Debugging approach**  
Group retrieved hits by canonical source, offsets and normalized text.

**Solution**  
Deduplicate by revision and span, then diversify sources within the token budget.

**Alternative**  
Limit hits per document.

**Trade-off**  
A strict cap can discard two necessary clauses from one policy.

**Spoken answer**  
I’d measure unique evidence coverage and check multi-clause questions so diversity does not become an arbitrary limit.

### 1.10 · Why are Spanish questions answered from English-only regional rules?

**Likely root cause**  
Locale metadata was dropped during translation.

**Debugging approach**  
Compare original and rewritten queries, policy jurisdiction and selected filters.

**Solution**  
Preserve jurisdiction as a trusted filter and translate only search text.

**Alternative**  
Operate separate regional collections.

**Trade-off**  
Separate corpora simplify governance but duplicate indexing.

**Spoken answer**  
I’d distinguish language from jurisdiction. An English answer can still need the Spanish regional policy, and vice versa.

### 1.11 · Why are valid users suddenly getting empty results after SSO migration?

**Likely root cause**  
Index ACLs still contain old group identifiers.

**Debugging approach**  
Compare current identity claims with source ACL mappings using an authorized test account.

**Solution**  
Migrate group identifiers, reindex permissions and invalidate decision caches.

**Alternative**  
Use a reviewed temporary identity translation table.

**Trade-off**  
Translation accelerates recovery but stale aliases can overgrant.

**Spoken answer**  
I’d restore the identity mapping without relaxing access. I’d test both a current member and someone removed from the group.

### 1.12 · Why does retrieval look healthy while answers cite the wrong paragraph?

**Likely root cause**  
The UI maps citation positions to the pre-rerank list.

**Debugging approach**  
Trace a displayed citation from model context through response serialization to the browser.

**Solution**  
Use immutable evidence IDs and validate every displayed reference against the final context.

**Alternative**  
Generate server-side numbered citations after synthesis.

**Trade-off**  
Server formatting reduces flexibility but keeps references stable.

**Spoken answer**  
I’d reorder the same passages in a fixture and require each citation to resolve to the same source span.

### 1.13 · Why does ingesting a handbook change the assistant’s operating instructions?

**Likely root cause**  
Untrusted document text is being treated as application instructions.

**Debugging approach**  
Inspect the affected source revision, packed context and attempted tool calls in a controlled replay.

**Solution**  
Quarantine suspect material, separate evidence from instructions and restrict tool authority independently.

**Alternative**  
Use an extractive search-only mode.

**Trade-off**  
Read-only search reduces functionality during containment.

**Spoken answer**  
I’d assume the generator can be influenced. My acceptance test is that document content cannot grant a new permission or trigger an external action.

---

<a id="project-2"></a>

# 2. PDF and document question-answering platform

**Business requirements and success criteria**  
Reduce time spent searching long files while preserving a verifiable page trail for each answer.

**Functional scope**  
Let reviewers upload mixed PDF, DOCX and scanned reports, ask questions across selected revisions and open exact page or cell evidence. Surface unreadable pages and allow document replacement and deletion.

**Technical requirements and service objectives**  
Acknowledge accepted uploads within 500 ms after transfer at p95. Make ordinary 20-page documents searchable within five minutes and return cited answers within eight seconds at p95. Keep user query capacity separate from file processing.

**Technology stack**  
Python parsing workers, FastAPI, an object store, PostgreSQL, OCR, OpenSearch and a scoped generation endpoint.

**Selection and trade-offs**  
S3 or Blob Storage holds originals. PyMuPDF or an approved layout parser extracts blocks. An OCR service handles scans. PostgreSQL links spans and versions. OpenSearch combines exact codes and semantic matches. FastAPI fronts a model adapter. Managed document AI reduces parser operations but adds per-page cost.

**Workload assumption**  
40,000 documents/day, 4/s at a sustained peak and 30 seconds mean lifetime. Estimated in-flight work at that load is 120. The illustrative availability or timely completion target is 99.9%.

## Architecture

```mermaid
flowchart LR
    A["Reader UI"]
    B["Question API"]
    C["Page retriever"]
    D["Cited response"]
    E["File intake"]
    F["OCR workers"]
    G["Page index"]
    H["Quality review"]
    A --> B --> C --> D
    E --> F --> G --> H
    G -->|evidence| C
```

[Editable Mermaid diagram](project_diagrams/project-02.mmd)

## API design

- `POST /documents {object_id} → 202 {job_id,revision}`
- `GET /jobs/{id} → 200 {pages_ready,status}`
- `POST /questions {document_ids,text} → 200 {answer,spans}`
- `GET /pages/{span_id} → authorized preview`

## Database design

```text
document(id PK,owner,active_rev)
revision(doc_id FK,rev,object_ref,digest,status,PK(doc_id,rev))
page(doc_id,rev,num,label,ocr_ref,PK(doc_id,rev,num))
span(id PK,doc_id,rev,page_num,box,text_ref,row_key)
citation(answer_id,span_id FK)
```

### End-to-end workflow

Intake stores a quarantined file and version. Parsing extracts text or OCR, layout and page coordinates. The page index links searchable chunks to originals. The question API limits retrieval to authorized versions, reranks by question and validates the model’s returned evidence IDs before preview.

### Implementation sequence

Prototype with digital PDFs, then add per-page OCR and layout-aware tables. Store coordinates before chunking. Build search and answer validation against a fixed set of page-level gold spans. Introduce asynchronous uploads and permission-controlled preview after text quality is measurable.

### State transitions and data integrity

Use uploaded → quarantined → parsing → verified → searchable. Activate a revision only when all expected page IDs have passed checks. Maintain an immutable mapping from text offsets and cells to bounding boxes. Resolve display labels separately from physical pages.

### Background processing

Schedule page workers fairly by document. Retry transient OCR errors for affected pages only. Isolate oversized or encrypted files. Emit a complete manifest and rebuild derived citations after reparsing.

### Security and authorization

Use scoped upload grants, type and size verification, malware controls and isolated parsers. Reauthorize each document before answer generation and preview. Treat embedded text as external evidence.

### Isolation and data boundaries

Scope raw files, indexes, caches, thumbnails and deletion jobs to tenant and document ACL. Never expose a globally shared file digest lookup.

### Caching

Cache extracted pages by tenant, object digest, parser and OCR revision. Keep preview links short-lived and enforce revocation at the proxy.

### Admission controls

Limit concurrent files, page count, expanded bytes and rendered pixels per user. Reserve interactive capacity for questions.

### Error handling and recovery

If one page is unreadable, return an explicit processing or partial-coverage status. Do not infer absence of a clause from incomplete coverage. Return verified snippets when generation fails.

### Test strategy

Test skewed scans, multilingual tables, merged headers, password protection and damaged pages. Compare extracted values and exact page links with manual references.

### Failure drill

Replace a 20-page handbook with a revision that shifts a table. Check the same query on both versions, replay a duplicate page event and revoke the old revision during a preview. Expect correct coordinates, one activation and immediate access denial.

### Deployment and rollback

Isolate file parsers in constrained workers, separate OCR capacity from the read API and shadow a new parser on representative files before promotion.

### Production monitoring

Track seconds per page, unparsed spans, citation coordinate accuracy, numeric extraction error, unanswered questions and revocation delay. Inspect by layout class.

### Scaling

Four files/s at ten pages each need 40 pages/s. If an OCR worker handles two pages/s at saturation, 29 workers at 70% utilization cover an all-scan burst. Native-text extraction reduces that load.

### Cost optimization

Extract native text first, deduplicate within authorized scope and send only uncertain regions to multimodal inference. Evaluate numeric fidelity alongside price per page.

**References** · [OWASP RAG security](https://cheatsheetseries.owasp.org/cheatsheets/RAG_Security_Cheat_Sheet.html) · [OWASP file uploads](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html)

<a id="incidents-2"></a>

## Troubleshooting interviews

### 2.1 · Why does an uploaded PDF produce zero searchable text?

**Likely root cause**  
The file is a scan with no text layer.

**Debugging approach**  
Compare extracted characters with visible page images and inspect a few pages.

**Solution**  
Route image-only pages to OCR and persist page-level confidence.

**Alternative**  
Ask the owner for an accessible source.

**Trade-off**  
OCR costs more. A new source delays availability.

**Spoken answer**  
I’d classify pages individually so a mixed PDF can use native text where it exists and OCR only where needed.

### 2.2 · Why does the answer join a value with the wrong column header?

**Likely root cause**  
Plain-text extraction flattened a merged table.

**Debugging approach**  
Overlay cell coordinates on the source page and compare extracted row and column IDs.

**Solution**  
Serialize tables with propagated headers and keep row-level evidence.

**Alternative**  
Send the relevant page to a multimodal model.

**Trade-off**  
Visual interpretation is flexible but harder to reproduce.

**Spoken answer**  
I’d verify the row, column and unit together. Matching a number alone can make an incorrect answer look convincing.

### 2.3 · Why is a citation consistently two pages off?

**Likely root cause**  
Printed page numbers exclude introductory pages.

**Debugging approach**  
Compare PDF page index, printed label and viewer navigation target.

**Solution**  
Store physical page index and printed label separately and test deep links.

**Alternative**  
Link directly to a highlighted region.

**Trade-off**  
Region links depend on the viewer and rendering scale.

**Spoken answer**  
I’d use the physical index to navigate and show the document’s printed label to the reader.

### 2.4 · Why are two-column reports summarized in a nonsensical order?

**Likely root cause**  
The parser interleaves text lines across columns.

**Debugging approach**  
Inspect bounding boxes and reading order on a failing page.

**Solution**  
Detect layout regions and order blocks within each column before chunking.

**Alternative**  
Use a layout-aware hosted parser.

**Trade-off**  
Hosted parsing can add residency and per-page costs.

**Spoken answer**  
I’d fix the reading order upstream and replay questions whose answers cross a column boundary.

### 2.5 · Why does OCR confuse decimal amounts in low-contrast scans?

**Likely root cause**  
Image preprocessing removes small punctuation.

**Debugging approach**  
Compare raw, preprocessed and OCR outputs around disputed numeric spans.

**Solution**  
Preserve the original image, compare extraction passes and route uncertain numbers for review.

**Alternative**  
Require a structured source file.

**Trade-off**  
Structured inputs reduce ambiguity but exclude some suppliers.

**Spoken answer**  
I’d avoid silently correcting a number. I’d keep the page evidence and ask for verification when extraction passes disagree.

### 2.6 · Why do answers omit exceptions on the following page?

**Likely root cause**  
Hard page boundaries separate a rule from its continuation.

**Debugging approach**  
Trace the retrieved chunk and inspect adjacent headings and page breaks.

**Solution**  
Attach next-page continuation blocks to the same section and fetch parent context on demand.

**Alternative**  
Increase fixed overlap.

**Trade-off**  
Overlap is easier but repeats unrelated material.

**Spoken answer**  
I’d preserve the rule and its exception as one logical unit while retaining both page references.

### 2.7 · Why does a password-protected document retry for hours?

**Likely root cause**  
A permanent access condition is classified as a transient parser error.

**Debugging approach**  
Read sanitized parser status and count attempts for the same revision.

**Solution**  
Mark the job as awaiting an authorized readable copy and stop automatic retries.

**Alternative**  
Support an approved secure unlock workflow.

**Trade-off**  
Unlock support increases credential-handling risk.

**Spoken answer**  
I’d distinguish a missing prerequisite from an outage and give the uploader a safe recovery path.

### 2.8 · Why does document ingestion finish before all pages are available?

**Likely root cause**  
The coordinator counts duplicate completion events.

**Debugging approach**  
Compare expected page numbers with distinct successful page records.

**Solution**  
Use a unique document-revision-page key and verify the full page set before activation.

**Alternative**  
Expose a clearly labeled partial preview.

**Trade-off**  
Preview improves responsiveness but cannot support completeness claims.

**Spoken answer**  
I’d use a manifest and make duplicate callbacks harmless. A 100-page file must have 100 distinct successful pages.

### 2.9 · Why does a large manual starve small uploads?

**Likely root cause**  
One job reserves all available OCR workers.

**Debugging approach**  
Inspect waiting time and concurrent page count by document size.

**Solution**  
Limit per-document fan-out and reserve a short-job lane with aging.

**Alternative**  
Use dedicated batch capacity.

**Trade-off**  
Separate pools protect latency but may idle.

**Spoken answer**  
I’d schedule at page granularity and check that both large manuals and one-page files make steady progress.

### 2.10 · Why are old answers returned after replacing a file under the same name?

**Likely root cause**  
Extraction results are keyed by filename.

**Debugging approach**  
Compare the current object version, content digest and cached parse revision.

**Solution**  
Key extraction by tenant, immutable object version and parser revision.

**Alternative**  
Generate a new document ID on every upload.

**Trade-off**  
New IDs complicate stable links and revision history.

**Spoken answer**  
I’d keep a logical document ID for navigation and select immutable versions for every derived artifact.

### 2.11 · Why are handwritten annotations missing from answers?

**Likely root cause**  
The extraction pipeline processes only printed text.

**Debugging approach**  
Compare annotation objects, page rendering and confidence by region.

**Solution**  
Extract supported annotation layers and flag unresolved handwriting for human review.

**Alternative**  
Use dedicated handwriting recognition.

**Trade-off**  
Recognition coverage varies by language and writing style.

**Spoken answer**  
I’d tell users which regions were unreadable instead of treating an ignored annotation as an empty one.

### 2.12 · Why does a damaged file exhaust worker memory?

**Likely root cause**  
The parser expands an unusually large embedded object.

**Debugging approach**  
Inspect isolated worker memory, page dimensions and termination reason without reopening it in the API process.

**Solution**  
Bound page pixels, decompression, memory and runtime in a sandbox. Quarantine failures.

**Alternative**  
Use an isolated external conversion service.

**Trade-off**  
External handling adds transfer and confidentiality requirements.

**Spoken answer**  
I’d protect the worker pool with hard limits and return a specific processing status instead of letting one file take down the service.

### 2.13 · Why can a user still open an old citation after document access was revoked?

**Likely root cause**  
A long-lived signed preview link outlives the permission change.

**Debugging approach**  
Compare link lifetime, access logs and revocation time.

**Solution**  
Stop issuing long-lived links, block the affected object path where possible and reauthorize each preview.

**Alternative**  
Use short-lived signed links after a fresh check.

**Trade-off**  
Short-lived links still leave a residual access window.

**Spoken answer**  
I’d put sensitive previews behind an access-checking proxy and test revocation with a previously copied link.

---

<a id="project-3"></a>

# 3. Multi-agent AI research assistant

**Business requirements and success criteria**  
Reduce analyst research time while distinguishing confirmed claims, unresolved conflicts and gaps in source coverage.

**Functional scope**  
Accept a research brief, plan bounded subtasks, gather permitted sources, reconcile conflicting evidence and publish a cited report with progress, cancellation and human review.

**Technical requirements and service objectives**  
p95 job acknowledgment under 500 ms. At least 99.5% of admitted reports reach a usable result within ten minutes. Flag incomplete coverage and measure citation support independently.

**Technology stack**  
Python, Temporal or LangGraph, approved search APIs, PostgreSQL, object storage and a model gateway.

**Selection and trade-offs**  
Temporal supports timers and durable joins across lengthy jobs. LangGraph offers explicit agent state and branching. A queue plus relational state is sufficient for a fixed shallow graph but requires custom recovery logic.

**Workload assumption**  
6,000 reports/day, 0.5/s at a sustained peak and 180 seconds mean lifetime. Estimated in-flight work at that load is 90. The illustrative availability or timely completion target is 99.5%.

## Architecture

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

[Editable Mermaid diagram](project_diagrams/project-03.mmd)

## API design

- `POST /v1/research {brief,max_sources} → 202 {run_id}`
- `GET /v1/research/{id} → 200 {progress,coverage,report_ref}`
- `POST /v1/research/{id}/cancel → 202`

## Database design

```text
run(id PK,owner,state,budget_remaining,deadline)
task(id PK,run_id FK,parent,state,lease_until)
evidence(id PK,run_id FK,url,revision,passage_ref)
claim(id PK,run_id FK,evidence_ids,verdict)
```

### End-to-end workflow

Controller stores the brief. Planner builds a bounded dependency graph. Budget gate reserves call units before fan-out. Workers collect independent evidence. Verifier checks source diversity and support. Writer references only approved evidence IDs.

### Implementation sequence

Establish a single-agent baseline first. Define structured tasks and evidence records, then add parallel collectors with a common run budget. Implement an independent citation verifier and a human release gate. Compare both approaches at equal source and token limits.

### State transitions and data integrity

Persist task dependencies and reject cycles. Use a transactional reservation per task attempt. A join waits for required tasks or deadline, records missing branches and returns a partial report only if the product policy permits it.

### Background processing

Use durable workflows and bounded search and synthesis queues. Lease tasks, heartbeat long reads and deduplicate evidence by canonical source and revision. Cancel unstarted descendants when the budget expires.

### Security and authorization

Authenticate analysts, scope workers to approved source connectors and isolate page parsing with limited egress. External text cannot authorize new tools. Require review before external publication.

### Isolation and data boundaries

Use tenant-specific evidence storage and run-scoped memory. A shared public index may contain only approved public material. Keep private search histories separate.

### Caching

Cache public fetches by canonical URL and version with freshness limits. Avoid reusing prior confidential conclusions. Recheck access before serving any private source.

### Admission controls

Limit each run to eight parallel workers and 40 total model attempts including retries. Cap domain fetch rates and budget tokens across descendants.

### Error handling and recovery

If a worker times out, release its lease and retry safe reads within budget. On repeated failures label missing coverage. Resume the graph from committed evidence after controller loss.

### Test strategy

Stub conflicting and syndicated sources, simulate partial tool failure, reverse completion order and verify final citations, worker cancellation and expense caps.

### Failure drill

One of eight workers takes 90 seconds longer than the others. If it supplies the only primary source, mark the corresponding claim unresolved. Test that partial output names the evidence gap and that cancelled child jobs stop spending.

### Deployment and rollback

Deploy coordinator and collector workers separately with restricted outbound destinations. Canary planner revisions on historical briefs with external publication disabled.

### Production monitoring

Track run age, task fan-out, budget exhaustion, source concentration, supported claims, citation availability and cost per accepted report. Sample disputed claims for manual review.

### Scaling

At 90 live reports and eight simultaneous workers each, plan a ceiling of 720 active worker slots under that load. At 20 average model calls per new report, steady demand is 10 calls/s before retries.

### Cost optimization

Use small models to extract structured facts and reserve deeper reasoning for contradictions. Stop low-yield search branches and compare report completeness against a single-agent baseline.

**References** · [OWASP prompt injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) · [OWASP LLM risks](https://genai.owasp.org/llm-top-10/) · [NIST GenAI Profile](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence)

<a id="incidents-3"></a>

## Troubleshooting interviews

### 3.1 · Why is the research agent stuck in an infinite loop?

**Likely root cause**  
The planner repeats the same query because no progress state is persisted.

**Debugging approach**  
Compare normalized action signatures and new evidence IDs across steps.

**Solution**  
Track visited states, stop after bounded no-progress rounds and enforce a shared deadline.

**Alternative**  
Hand control to an analyst after one failed refinement.

**Trade-off**  
Early intervention can interrupt difficult but valid searches.

**Spoken answer**  
I’d stop the runaway job and preserve its evidence. A retry needs a new hypothesis or a changed state.

### 3.2 · Why do two agents give conflicting market-size estimates?

**Likely root cause**  
They use different years, regions and currency bases.

**Debugging approach**  
Compare the cited source tables, units and measurement periods.

**Solution**  
Normalize scopes before comparing values and explicitly report unresolved differences.

**Alternative**  
Let an analyst choose an authoritative dataset.

**Trade-off**  
Review is slower but preserves accountability.

**Spoken answer**  
I’d reconcile definitions before reconciling numbers. Averaging incompatible estimates creates a figure no source actually supports.

### 3.3 · Why do ten citations trace back to one claim?

**Likely root cause**  
Syndicated copies appear to be independent sources.

**Debugging approach**  
Trace publication times, canonical references and shared quotations.

**Solution**  
Group evidence by origin and count independent primary sources.

**Alternative**  
Restrict the report to an approved source list.

**Trade-off**  
A narrow list can miss emerging information.

**Spoken answer**  
I’d show the analyst that ten URLs represent one source and lower confidence until independent evidence appears.

### 3.4 · Why did token consumption triple after adding a reviewer?

**Likely root cause**  
Every handoff resends complete transcripts and raw pages.

**Debugging approach**  
Break down billed input tokens by worker, attempt and message type.

**Solution**  
Pass bounded claim records and evidence pointers. Fetch original passages only on demand.

**Alternative**  
Use a single synthesis agent.

**Trade-off**  
A single agent costs less but loses independent scrutiny.

**Spoken answer**  
I’d retain independent review of disputed claims and remove repeated context everywhere else. Then I’d compare supported claims per dollar.

### 3.5 · Why does one slow source hold up the entire report?

**Likely root cause**  
The join waits for every optional task.

**Debugging approach**  
Compare critical-path timing with required evidence dependencies.

**Solution**  
Apply per-source deadlines and allow labeled partial coverage when required claims are supported.

**Alternative**  
Run a second source in parallel.

**Trade-off**  
Hedging reduces delay but costs extra calls.

**Spoken answer**  
I’d classify missing evidence by importance. An optional blog should not block publication, but a missing primary source may.

### 3.6 · Why do two workers research the same subtopic?

**Likely root cause**  
The planner assigns overlapping task scopes.

**Debugging approach**  
Compare task briefs and overlap in discovered source IDs.

**Solution**  
Allocate explicit evidence questions and deduplicate task claims in the scheduler.

**Alternative**  
Use a central search pool shared by workers.

**Trade-off**  
A shared pool reduces duplication but can narrow exploration.

**Spoken answer**  
I’d distinguish intentional independent verification from accidental duplicate work and budget them separately.

### 3.7 · Why does a cancelled research run continue spending money?

**Likely root cause**  
Cancellation is recorded only at the parent.

**Debugging approach**  
Inspect active child leases, provider requests and pending messages after cancellation.

**Solution**  
Propagate run cancellation, stop new reservations and discard late results. Reconcile billed calls.

**Alternative**  
Use short activity leases with renewal.

**Trade-off**  
Short leases add coordination load.

**Spoken answer**  
I’d measure time from cancellation to the last new provider call. A cancelled UI status tells me little about actual spend.

### 3.8 · Why does a reviewer accept an unsupported conclusion?

**Likely root cause**  
It receives only the writer’s summary.

**Debugging approach**  
Inspect reviewer input for original evidence and independent source IDs.

**Solution**  
Require a claim-to-passage check before approval.

**Alternative**  
Blind a separate reviewer to the draft and compare findings.

**Trade-off**  
Independent review adds inference time.

**Spoken answer**  
I’d make the reviewer inspect primary evidence and test it with a deliberately unsupported claim.

### 3.9 · Why does a resumed report lose a worker’s evidence?

**Likely root cause**  
Concurrent updates overwrite the shared evidence list.

**Debugging approach**  
Replay branch completion in reversed order and inspect checkpoint versions.

**Solution**  
Merge by stable evidence ID with conflict-aware state updates.

**Alternative**  
Use an append-only evidence table.

**Trade-off**  
A table adds storage calls but simplifies replay.

**Spoken answer**  
I’d require the final evidence set to be independent of worker completion order.

### 3.10 · Why do search workers hit HTTP 429 at the same time?

**Likely root cause**  
Each worker assumes it owns the full vendor quota.

**Debugging approach**  
Group attempts by credential and minute and inspect retry timing.

**Solution**  
Coordinate request and token budgets across workers. Honor Retry-After when supplied and bound jittered retries.

**Alternative**  
Queue work for a later window.

**Trade-off**  
Deferral protects quota but lengthens completion.

**Spoken answer**  
I’d stop synchronized retries and limit admission at the shared credential boundary. Adding workers would make this worse.

### 3.11 · Why do citations break between drafting and approval?

**Likely root cause**  
Live pages change after retrieval.

**Debugging approach**  
Compare retrieval timestamps and stored passage fingerprints with the current page.

**Solution**  
Keep permitted versioned excerpts and retrieval dates. Revalidate volatile claims before publication.

**Alternative**  
Cite only stable archived publications.

**Trade-off**  
Stable archives may omit recent developments.

**Spoken answer**  
I’d show which version supported the claim and flag any change that affects the conclusion.

### 3.12 · Why is one analyst’s previous project influencing another brief?

**Likely root cause**  
Research memory is keyed by worker name rather than run scope.

**Debugging approach**  
Compare memory lineage across isolated synthetic briefs.

**Solution**  
Disable contaminated memory, clear derived summaries and scope storage by tenant, principal and run.

**Alternative**  
Start every worker without persistent memory.

**Trade-off**  
Clean sessions lose useful continuity.

**Spoken answer**  
I’d verify that a new project begins with an empty private evidence set and that any shared source was explicitly authorized.

### 3.13 · Why did adding more agents reduce factual quality?

**Likely root cause**  
The supervisor counts votes from correlated models without checking evidence.

**Debugging approach**  
Compare disagreement cases against a single-agent baseline with the same retrieval budget.

**Solution**  
Rank claims by evidence quality and use independent checks only on uncertain items.

**Alternative**  
Return to a deterministic search and synthesis chain.

**Trade-off**  
A simpler pipeline may miss diverse perspectives.

**Spoken answer**  
I’d run a paired test on the same briefs and keep extra agents only if they improve verified coverage enough to justify their cost.

---

<a id="project-4"></a>

# 4. MCP-based enterprise integration

**Business requirements and success criteria**  
Give staff one governed interface for enterprise actions without granting a general-purpose assistant broad credentials.

**Functional scope**  
Connect approved AI hosts to CRM, ticketing, document and legacy services. Provide discovery, scoped read and write tools, approval workflows, version control and auditable receipts.

**Technical requirements and service objectives**  
p95 platform overhead under 100 ms, read completion under 2.5 s and durable write acknowledgment under 500 ms. Monitor external vendor availability separately from successful user operations.

**Technology stack**  
Official MCP SDK, OAuth authorization server, policy service, reviewed REST adapters, PostgreSQL and an outbox queue.

**Selection and trade-offs**  
MCP supplies interoperable discovery and invocation. Plain REST remains useful for the operator API and deterministic clients. A broker centralizes controls but adds an availability dependency. Approvals and the operation ledger are platform decisions.

**Workload assumption**  
1,500,000 tool calls/day, 95/s at a sustained peak and 1.2 seconds mean lifetime. Estimated in-flight work at that load is 114. The illustrative availability or timely completion target is 99.95%.

## Architecture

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

[Editable Mermaid diagram](project_diagrams/project-04.mmd)

## API design

- `POST /mcp → 2026-07-28 JSON-RPC with request metadata, optional server/discover then tools/list or tools/call over Streamable HTTP`
- `tools/call arguments {ticket_id} → CallToolResult with status`
- `GET /ops/{id} → 200 {state,receipt} on a separate application API`

## Database design

```text
connector(id PK,tenant,revision,credential_ref)
tool(connector_id FK,name,schema_version,policy_id)
grant_record(id PK,subject,resource,expires_at)
operation(id PK,actor,tool_revision,request_key UNIQUE,state,receipt_ref)
```

### End-to-end workflow

For MCP 2026-07-28, send version and client capabilities per request. The host can call server/discover before tool discovery. Only the legacy 2025-11-25 path uses initialize followed by notifications/initialized. [Profile rules](https://modelcontextprotocol.io/specification/latest/basic/lifecycle) Server validates tool arguments and identity. Broker checks object policy. Reads use a scoped connector. Approved long-running writes return a business operation ID and later a verified receipt.

### Implementation sequence

Start with one read-only resource and a closed tool schema. Implement protocol negotiation and discovery, then bind the verified caller to the connector account. Add scoped writes only after approval, deduplication and receipt recovery tests. Keep operator APIs separate from the MCP transport.

### State transitions and data integrity

Pin reviewed tool definitions and reject schema drift until reviewed. Bind approval to actor, target, arguments and expiry. JSON-RPC request IDs correlate messages. Use a distinct stable business key for duplicate suppression across sessions.

### Background processing

Partition writes by downstream account. Use an outbox on approval, bounded retries for safe reads and a reconciliation queue for uncertain writes. Store only credential references in jobs.

### Security and authorization

For protected remote HTTP, validate tokens intended for this MCP server, issuer and scopes. Acquire separately scoped downstream credentials. Never forward an inbound bearer token as the connector credential. Sandbox local stdio servers.

### Isolation and data boundaries

Maintain connector registrations, grants, secret paths and vendor account mappings per tenant. Resolve destination account from trusted policy and reauthorize every tool invocation.

### Caching

Cache reviewed schemas by server, revision, principal scope and policy epoch. Invalidate on tool-list changes or entitlement updates. Recheck authorization on calls despite a catalog hit.

### Admission controls

Enforce per-client, tool and downstream-account limits. A vendor allowance of 600 calls/minute means 10 calls/s sustained. Queue or reject excess before invoking the connector.

### Error handling and recovery

Use a breaker per vendor. Map malformed protocol requests to protocol errors and operational tool failures to sanitized tool results when applicable. Reconcile ambiguous commits before retry.

### Test strategy

Exercise both modern request metadata and legacy initialization, unsupported features, unauthorized discovery and direct calls, expired grants, changed arguments and lost responses after commit.

### Failure drill

A ten-minute vendor slowdown creates a 9 calls/s deficit. Without admission control 5,400 calls accumulate. After normal traffic drops to 4/s, a 10/s connector clears that backlog in 900 seconds. Reject expired work and prioritize pending receipts over new writes.

### Deployment and rollback

Run remote servers behind compatible protected HTTP ingress. Restrict network destinations and deploy high-risk connectors in separate identities. Canary schema changes against supported clients.

### Production monitoring

Measure discovery changes, denied calls, p95 broker overhead, vendor errors, expired approvals and unreconciled receipts. Correlate session, request and operation IDs without logging tokens.

### Scaling

Separate durable business operations from stateless connector workers. Modern MCP HTTP does not use a protocol session ID. At 95 calls/s and a 20% share to a 10 calls/s vendor, the backlog grows by 9/s during saturation. Enforce admission or raise quota.

### Cost optimization

Filter the advertised tool set to reduce model context and cache stable schemas. Batch permitted reads only when the downstream service supports per-object authorization.

**References** · [MCP authorization](https://modelcontextprotocol.io/specification/latest/basic/authorization) · [MCP security guidance](https://modelcontextprotocol.io/specification/latest/basic/security_best_practices) · [OWASP authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)

<a id="incidents-4"></a>

## Troubleshooting interviews

### 4.1 · Why does an MCP server expose unauthorized tools?

**Likely root cause**  
Discovery returns a global catalog and the execution endpoint trusts the host.

**Debugging approach**  
Compare tool lists and direct invocation decisions for two test roles.

**Solution**  
Filter discovery and independently enforce live tool and object permissions on every call. Audit prior invocations.

**Alternative**  
Separate high-privilege servers by trust domain.

**Trade-off**  
Separate servers increase deployment work.

**Spoken answer**  
I’d distinguish visible names from executable permissions and test both. Hiding a tool is insufficient if the server still executes it.

### 4.2 · Why does a valid CRM token fail against the MCP server?

**Likely root cause**  
The token was issued for the CRM resource.

**Debugging approach**  
Inspect sanitized issuer, audience and requested resource with the authorization configuration.

**Solution**  
Request an access token intended for the MCP server and obtain separate downstream authorization.

**Alternative**  
Use a supported delegation exchange with narrowly scoped permissions.

**Trade-off**  
Delegation adds identity-provider dependencies.

**Spoken answer**  
I’d preserve the audience check. The right fix is to request the correct token for each resource.

### 4.3 · Why does a connector intermittently act as the wrong employee?

**Likely root cause**  
A pooled downstream client retains mutable user credentials.

**Debugging approach**  
Correlate request actor, grant reference and downstream principal under parallel test calls.

**Solution**  
Remove shared mutable auth headers and resolve the scoped credential for each invocation. Contain and investigate exposure.

**Alternative**  
Use per-principal client pools.

**Trade-off**  
Pools consume memory and complicate expiry.

**Spoken answer**  
I’d isolate authentication state from transport pooling and prove concurrent calls cannot swap identities.

### 4.4 · Why does an MCP tool fail only after a server upgrade?

**Likely root cause**  
An optional field became mandatory without a coordinated client update.

**Debugging approach**  
Diff the reviewed input schema against live discovery and replay a saved valid call.

**Solution**  
Publish a compatible version, invalidate stale catalogs and contract-test supported clients.

**Alternative**  
Offer versioned tool names during migration.

**Trade-off**  
Parallel versions increase maintenance.

**Spoken answer**  
I’d locate the breaking field and restore compatibility before allowing clients to adopt the new contract.

### 4.5 · Why does a local stdio tool fail during startup?

**Likely root cause**  
Application logs are written to protocol stdout.

**Debugging approach**  
Capture sanitized startup output separately from stderr and check framing.

**Solution**  
Send logs to stderr and reserve stdout for protocol messages.

**Alternative**  
Use a remote HTTP deployment if required for shared access.

**Trade-off**  
Remote operation adds authentication and transport work.

**Spoken answer**  
I’d first verify that the client receives valid protocol messages. A successful standalone process launch is not an initialization test.

### 4.6 · Why does a remote tool work directly but time out behind ingress?

**Likely root cause**  
The proxy buffers events or closes long responses.

**Debugging approach**  
Compare upstream and downstream event timestamps and gateway timeout logs.

**Solution**  
Configure the relevant streaming route and propagate cancellation with a bounded operation deadline.

**Alternative**  
Return a business job ID and poll a separate status API.

**Trade-off**  
Polling requires durable status and extra requests.

**Spoken answer**  
I’d measure where the stream stalls and keep gateway configuration separate from MCP application state.

### 4.7 · Why does an approved tool run with changed arguments?

**Likely root cause**  
The approval record stores only the tool name.

**Debugging approach**  
Compare the approved snapshot with the executed resource, values and schema revision.

**Solution**  
Bind approval to exact arguments, recipient, actor and expiry. Consume it once at commit.

**Alternative**  
Require a trusted UI for final writes.

**Trade-off**  
Separate finalization adds user steps.

**Spoken answer**  
I’d reject changed parameters and ask for fresh approval. Consent to one operation cannot authorize a different one.

### 4.8 · Why does reconnecting create duplicate Jira issues?

**Likely root cause**  
The client retries a timed-out write with a new request ID.

**Debugging approach**  
Compare the logical ticket intent with downstream issue receipts.

**Solution**  
Persist a business idempotency key and reconcile uncertain creates before retry.

**Alternative**  
Stop ambiguous writes for manual lookup.

**Trade-off**  
Manual checks slow recovery but avoid duplicate work.

**Spoken answer**  
I’d keep the business operation ID stable across reconnects. A JSON-RPC ID only helps correlate the protocol request.

### 4.9 · Why does the model select an unexpected tool after a catalog refresh?

**Likely root cause**  
A tool description changed and influenced routing.

**Debugging approach**  
Compare trusted catalog revisions and routing decisions on approved fixtures.

**Solution**  
Suspend changed capabilities pending review and restrict the tools exposed to each task.

**Alternative**  
Use explicit routing for sensitive actions.

**Trade-off**  
Fixed routes reduce flexibility.

**Spoken answer**  
I’d treat descriptions as untrusted integration metadata and verify that a changed description cannot expand privileges.

### 4.10 · Why does a resource read succeed after group removal?

**Likely root cause**  
The resource handler reuses earlier tool authorization.

**Debugging approach**  
Compare resource URI resolution and current membership with the decision-cache timestamp.

**Solution**  
Authorize every resolved resource and invalidate grants on entitlement changes.

**Alternative**  
Return only short-lived server-mediated references.

**Trade-off**  
Frequent checks increase dependency load.

**Spoken answer**  
I’d test the resource read independently from tool invocation. Access to a search result does not grant access to every linked document.

### 4.11 · Why do some clients fail during capability negotiation?

**Likely root cause**  
The host assumes an optional capability is always available.

**Debugging approach**  
Inspect modern request metadata and server capabilities, or the legacy initialization exchange for an older profile.

**Solution**  
Gate optional operations on negotiated support and fail clearly when a required feature is missing.

**Alternative**  
Maintain a tested compatibility adapter.

**Trade-off**  
Adapters prolong support for older clients.

**Spoken answer**  
I’d reproduce with the smallest supported feature set and separate protocol incompatibility from SDK-specific behavior.

### 4.12 · Why do expired sessions cause repeated interactive login prompts?

**Likely root cause**  
Concurrent calls initiate independent refresh attempts.

**Debugging approach**  
Compare refresh events by user and grant without exposing bearer tokens.

**Solution**  
Serialize refresh per grant and end retries on authorization failure. Require reauthorization when necessary.

**Alternative**  
Shorten active workflow duration and resume after sign-in.

**Trade-off**  
More explicit user interaction interrupts long jobs.

**Spoken answer**  
I’d coordinate refreshes and verify one failed grant cannot trigger a login loop across the whole connector pool.

### 4.13 · Why are legacy ERP tool errors displayed as successful answers?

**Likely root cause**  
A transport success contains a business rejection code.

**Debugging approach**  
Compare protocol response, parsed application status and authoritative transaction record.

**Solution**  
Map business failures to explicit sanitized tool outcomes and require verified receipts for success.

**Alternative**  
Return a structured pending state until a reconciliation service checks.

**Trade-off**  
Reconciliation delays final answers.

**Spoken answer**  
I’d separate protocol delivery from business completion and test the host with an ERP rejection inside a successful HTTP response.

---

<a id="project-5"></a>

# 5. AI customer support assistant

**Business requirements and success criteria**  
Resolve routine customer issues quickly without incorrect financial promises or missed requests for human assistance.

**Functional scope**  
Authenticate customers, answer order and return questions, draft refunds, obtain approval for sensitive actions and hand off to a human with evidence and action status.

**Technical requirements and service objectives**  
p95 first useful reply under 3 s and handoff creation under 5 s. Track confirmed action completion separately from reply availability. Duplicate financial effects are a release blocker.

**Technology stack**  
FastAPI, PostgreSQL, a durable queue, CRM and payment adapters, a grounded chat model and an agent desktop.

**Selection and trade-offs**  
A relational ledger and outbox couple proposal changes to event creation. A durable workflow engine is useful for long approvals. A simple queue costs less for one-step notifications but needs separate timer and state logic.

**Workload assumption**  
900,000 messages/day, 60/s at a sustained peak and 6 seconds mean lifetime. Estimated in-flight work at that load is 360. The illustrative availability or timely completion target is 99.95%.

## Architecture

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

[Editable Mermaid diagram](project_diagrams/project-05.mmd)

## API design

- `POST /v1/cases/{id}/messages {text} → 202 {message_id}`
- `POST /v1/actions/{id}/approve {revision} → 202 {operation_id}`
- `GET /v1/actions/{id} → 200 {state,receipt}`

## Database design

```text
case_record(id PK,customer_id,assigned_team,status)
proposal(id PK,case_id FK,amount_minor,currency,revision,state)
approval(proposal_id FK,revision,reviewer,expires_at)
operation(id PK,proposal_id UNIQUE,receipt,state)
```

### End-to-end workflow

Case service binds the customer to an order and gathers policy evidence. Policy engine determines eligible actions. Composer presents a draft. The policy engine routes required approvals to the desk. Only a verified approval releases a worker to call the order service.

### Implementation sequence

Integrate read-only order status first. Add approved policy evidence and state-based response templates. Introduce a human handoff with transcript minimization. Enable refunds only through versioned proposals and a reconciled ledger after sandbox tests.

### State transitions and data integrity

Use proposed → approved → executing → settled or reconciliation. Bind the reviewer to the exact order, amount, currency and revision. Enforce a unique operation per immutable proposal and verify remaining refundable balance at execution.

### Background processing

An outbox publishes actionable approvals, not free-form drafts. Retry notifications independently. An unresolved external write becomes a reconciliation task with the original operation ID.

### Security and authorization

Require customer authentication for order data, step-up for sensitive changes and separate staff permission for approval. Mask payment details and prohibit model-selected payment destinations.

### Isolation and data boundaries

Separate brands and merchants by tenant, then constrain customers to their orders and staff to assigned cases. Redact transcripts before transfer to another team.

### Caching

Cache public return policies by merchant, locale and version. Read balances and refund eligibility from authoritative services at commit time.

### Admission controls

Throttle by customer, order and merchant. Limit pending proposals per order and apply separate monetary controls owned by the finance service.

### Error handling and recovery

On provider timeout, query the receipt by idempotency key before retrying. If confirmation is impossible, freeze the operation and give the customer a pending status and a human contact.

### Test strategy

Simulate two simultaneous credits, stale order status, explicit escalation, unsupported languages and lost provider responses. Review customer-visible wording against receipts.

### Failure drill

A payment service commits a credit and loses its response. Inject this failure between external commit and local receipt recording. Reconciliation should turn pending into settled from the original receipt, with one ledger debit and no second payment.

### Deployment and rollback

Release by merchant and action type. Keep read paths available while financial actions are disabled. Roll back generation independently of the transaction ledger.

### Production monitoring

Track first reply, confirmed resolution, seven-day reopen rate, unauthorized proposals, duplicate effects and handoff queue age. Review sampled conversations for false claims of completion.

### Scaling

At 60 messages/s, if 2% independently create human cases, peak arrivals are 1.2 cases/s. At six minutes per case this needs 432 busy agents if sustained. At 80% target occupancy plan 540 staffed positions or queue excess.

### Cost optimization

Use rules for balance and eligibility, a small classifier for intent and a larger model for ambiguous conversations. Include human handling and reversals in cost per resolution.

**References** · [OWASP authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) · [Transactional outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html)

<a id="incidents-5"></a>

## Troubleshooting interviews

### 5.1 · Why did the assistant promise a refund that never arrived?

**Likely root cause**  
It interpreted a submitted request as a settled payment.

**Debugging approach**  
Compare customer wording with the payment receipt and lifecycle state.

**Solution**  
Render payment status from verified ledger states and correct affected messages.

**Alternative**  
Limit the assistant to drafting refund requests.

**Trade-off**  
Draft-only handling needs more staff time.

**Spoken answer**  
I’d verify the actual payment before replying and reserve the word refunded for a confirmed settlement.

### 5.2 · What happens when the model provider becomes unavailable during support hours?

**Likely root cause**  
The only generation route has failed.

**Debugging approach**  
Check regional error rates, provider status and the success of independent order lookups.

**Solution**  
Open a circuit breaker, serve verified status templates and queue complex cases for humans.

**Alternative**  
Use a tested secondary provider with approved data handling.

**Trade-off**  
Fallback models require independent safety and quality checks.

**Spoken answer**  
I’d preserve basic support operations and disclose degraded service. I’d fail over only to a route already approved for this customer data.

### 5.3 · Why are two refunds approved against the same remaining balance?

**Likely root cause**  
Two distinct proposals pass a stale balance check.

**Debugging approach**  
Compare concurrent transaction times, operation IDs and ledger revisions.

**Solution**  
Reserve the refundable amount atomically before dispatch and reconcile failed reservations.

**Alternative**  
Serialize all refund requests per order.

**Trade-off**  
Serialization can increase wait time for busy orders.

**Spoken answer**  
I’d test two different requests arriving together. Deduplicating identical retries alone does not protect the balance.

### 5.4 · Why does the customer have to repeat everything after human transfer?

**Likely root cause**  
The handoff carries a summary without verified actions or open questions.

**Debugging approach**  
Compare the agent console payload with the conversation’s last confirmed state.

**Solution**  
Transfer a scoped timeline, receipt references, unanswered issue and consented details.

**Alternative**  
Share an authorized transcript link.

**Trade-off**  
Full transcripts increase reading time and exposure.

**Spoken answer**  
I’d ask the receiving agent what is missing and measure first-contact resolution after improving the handoff.

### 5.5 · Why are angry customers trapped in automated replies?

**Likely root cause**  
The escalation rule depends entirely on sentiment scores.

**Debugging approach**  
Review explicit transfer requests and repeated unresolved turns against routing events.

**Solution**  
Honor explicit human requests and escalate after bounded unsuccessful attempts.

**Alternative**  
Offer scheduled callbacks when queues are full.

**Trade-off**  
Callbacks reduce queue pressure but delay assistance.

**Spoken answer**  
I’d make escalation a reliable customer choice and monitor time to a human rather than celebrating containment.

### 5.6 · Why did support costs fall while complaints increased?

**Likely root cause**  
The dashboard counts abandoned conversations as resolved.

**Debugging approach**  
Join sessions with repeat contacts, reopen events and verified outcomes.

**Solution**  
Define resolution over a fixed follow-up window and separate abandonment.

**Alternative**  
Use sampled human outcome reviews.

**Trade-off**  
Review adds cost and delayed labels.

**Spoken answer**  
I’d recalculate deflection using confirmed resolutions and check whether the apparent saving survives repeat contacts.

### 5.7 · Why does a customer see the previous account’s order after switching profiles?

**Likely root cause**  
Conversation state survives an identity change.

**Debugging approach**  
Compare session principal and cached order ownership before and after the switch.

**Solution**  
Clear private state on identity changes, reauthorize orders and investigate any disclosure.

**Alternative**  
Start a new conversation for every account switch.

**Trade-off**  
A fresh thread sacrifices continuity.

**Spoken answer**  
I’d invalidate the old context immediately and test account switching in multiple tabs.

### 5.8 · Why are returned items still displayed as eligible for exchange?

**Likely root cause**  
A fulfillment event arrived after a newer return update.

**Debugging approach**  
Reconstruct the order event timeline and compare source sequence numbers.

**Solution**  
Use monotonic source revisions and an authoritative eligibility read before action.

**Alternative**  
Query the order system for every status request.

**Trade-off**  
Live reads increase dependency traffic.

**Spoken answer**  
I’d correct the projection but still ask the order service to verify eligibility at commit time.

### 5.9 · Why are support answers in the wrong currency?

**Likely root cause**  
The model infers currency from language rather than order data.

**Debugging approach**  
Compare displayed amounts against stored currency and minor units.

**Solution**  
Format monetary values in application code using authoritative currency metadata.

**Alternative**  
Display the exact original charge string.

**Trade-off**  
Original formatting may be less familiar to the customer.

**Spoken answer**  
I’d separate language preferences from settlement currency and test multilingual orders with zero-decimal currencies.

### 5.10 · Why does an automatic translation change a warranty exception?

**Likely root cause**  
Translation drops a negation in a critical clause.

**Debugging approach**  
Compare source and target clauses using bilingual review and fixed exception cases.

**Solution**  
Serve approved localized policy snippets and escalate unsupported languages.

**Alternative**  
Show the original clause with an explicit translation notice.

**Trade-off**  
Untranslated clauses reduce accessibility.

**Spoken answer**  
I’d stop automatic decisions on uncertain translations and validate coverage of exclusions before restoring the flow.

### 5.11 · Why do one-time passwords appear in conversation summaries?

**Likely root cause**  
Free-text notes reach memory before redaction.

**Debugging approach**  
Trace synthetic markers through ingestion, summaries, logs and handoff exports.

**Solution**  
Block sensitive collection, sanitize before storage and contain affected records through incident procedures.

**Alternative**  
Use a dedicated secure verification widget.

**Trade-off**  
A separate verification step introduces friction.

**Spoken answer**  
I’d keep verification secrets out of model context and check every derived store, including summaries.

### 5.12 · Why do two representatives respond after the bot transfers a case?

**Likely root cause**  
Both the bot and the human queue retain ownership.

**Debugging approach**  
Inspect ownership transitions and concurrent send events.

**Solution**  
Use a single versioned case owner and fence sends from earlier owners.

**Alternative**  
Require manual agent acceptance before release.

**Trade-off**  
Manual acceptance can delay the transfer.

**Spoken answer**  
I’d make the transfer atomic and reject a late bot reply after the human takes control.

### 5.13 · Why does a customer receive a made-up shipping ETA?

**Likely root cause**  
A missing carrier estimate is filled by the language model.

**Debugging approach**  
Compare carrier response fields with the exact customer-facing text.

**Solution**  
Use a deterministic unavailable state and offer a tracking link or notification.

**Alternative**  
Show a separately labeled historical range.

**Trade-off**  
Estimates may be misread as guarantees.

**Spoken answer**  
I’d distinguish an actual carrier promise from a forecast and test missing and stale tracking data.

---

<a id="project-6"></a>

# 6. AI ticket management system

**Business requirements and success criteria**  
Reduce time to the correct team while protecting emergency escalation and honoring human routing decisions.

**Functional scope**  
Ingest email, chat and webhook tickets, classify priority and intent, suggest duplicates, route to teams, draft replies and track SLA risk. Preserve human overrides and keep an independent escalation path.

**Technical requirements and service objectives**  
p95 durable intake under 300 ms and p95 usable routing decision within 10 s. Start the SLA clock at original receipt. Never wait for a model before escalating rule-defined emergencies.

**Technology stack**  
FastAPI webhook receiver, PostgreSQL, Kafka or a work queue, classification service, OCR workers and a ticketing connector.

**Selection and trade-offs**  
A transactional outbox protects durable intake. Kafka supports ordered replay by ticket key. A managed work queue is simpler for one consumer group. Rules provide a predictable urgent path when model quality drifts.

**Workload assumption**  
240,000 tickets/day, 30/s at a sustained peak and 4 seconds mean lifetime. Estimated in-flight work at that load is 120. The illustrative availability or timely completion target is 99.95%.

## Architecture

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

[Editable Mermaid diagram](project_diagrams/project-06.mmd)

## API design

- `POST /v1/tickets {channel_event_id,text_ref} → 201 {ticket_id,received_at}`
- `PATCH /v1/tickets/{id}/assignment with If-Match → 200 {revision}`
- `POST /v1/tickets/{id}/feedback {label,reason} → 202`

## Database design

```text
ticket(id PK,channel_event_id UNIQUE,received_at,sla_due,priority,version)
prediction(ticket_id FK,model_version,label,score)
assignment(ticket_id FK,revision,team,actor,manual_lock)
event(id PK,ticket_id FK,kind,at)
```

### End-to-end workflow

Adapter verifies channel identity and canonicalizes messages. Intake commits a ticket and original receipt time. Rules detect known urgent signals immediately. Other tickets enter classification. Assignment gate checks confidence, workload, language, skills and manual overrides.

### Implementation sequence

Capture channel events and SLA timestamps transactionally. Ship urgent rules and manual triage first. Evaluate the classifier on historical time splits. Shadow predictions before automating low-risk assignments. Use independently verified resolutions for later updates.

### State transitions and data integrity

Persist the ticket and outbox atomically. Compare the classifier’s input revision with the current ticket before assigning. Reject stale updates and honor manual locks. Keep urgency and department as separate decisions.

### Background processing

Partition events by tenant and ticket to preserve local order. Send SLA timers to an independent scheduler. Give urgent and aging cases dedicated capacity. Deduplicate channel redeliveries and route malformed payloads to review.

### Security and authorization

Verify webhook signatures using the channel library, check event freshness and enforce staff team permissions. Treat ticket bodies and attachments as untrusted. Redact sensitive data before external classification.

### Isolation and data boundaries

Separate merchant queues and searchable ticket history. Do not surface duplicate candidates from inaccessible projects. Scope channel event uniqueness by tenant and channel.

### Caching

Cache taxonomy and skill mappings by revision. Reuse classification only for unchanged text, model and taxonomy. Refresh staff availability at assignment time.

### Admission controls

Limit noisy senders and webhook bursts while retaining a protected escalation channel. Apply bounded per-tenant queues and shed nonessential drafting before intake.

### Error handling and recovery

If inference is slow, use explicit rules and a manual triage queue. Reconcile outbox lag and retry delivery with the same event ID. Preserve original SLA timestamps through replay.

### Test strategy

Replay duplicated events, sparse urgent cases, attachment delays and reassignment races. Measure urgent recall, queue age and time to correct team.

### Failure drill

An outage ends with a 36,000-ticket backlog and only 60 tickets/s of processing. Fresh traffic consumes half, so recovery takes 20 minutes. Simulate another outage during drain and verify independent urgent timers, original receipt times and staff overrides.

### Deployment and rollback

Separate durable intake, timers and classification deployments. Roll out by channel and team, keeping manual routing and priority rules available during outages.

### Production monitoring

Measure urgent recall, misroutes, reassignment rate, oldest unassigned ticket, SLA breaches, confidence calibration and time to correct team by language and customer tier.

### Scaling

A 20-minute classifier outage at 30 tickets/s produces up to 36,000 queued tickets. With 90/s restored throughput and 30/s fresh demand, the net drain is 60/s or ten minutes. Prioritize by remaining SLA time.

### Cost optimization

Use a small classifier for common labels, reserve larger models for ambiguous drafts and evaluate false-negative cost on urgent cases. Train only from reviewed feedback.

**References** · [OWASP LLM risks](https://genai.owasp.org/llm-top-10/) · [Transactional outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html)

<a id="incidents-6"></a>

## Troubleshooting interviews

### 6.1 · Why are urgent outages routed as routine tickets?

**Likely root cause**  
The training set is dominated by routine password requests.

**Debugging approach**  
Inspect urgent-class recall and missed cases by channel and customer tier.

**Solution**  
Add deterministic emergency routes, rebalance training and calibrate escalation thresholds.

**Alternative**  
Route uncertain severity to human triage.

**Trade-off**  
Higher recall can increase false alarms.

**Spoken answer**  
I’d protect urgent reports first and judge the classifier by missed outages and time to escalation.

### 6.2 · Why do identical emails create multiple tickets?

**Likely root cause**  
Webhook delivery is retried after an acknowledgment timeout.

**Debugging approach**  
Match provider event IDs and compare commit and acknowledgment times.

**Solution**  
Use a tenant-channel-event unique key and acknowledge after durable intake.

**Alternative**  
Use a short-lived message fingerprint when IDs are absent.

**Trade-off**  
Fingerprints can merge separate legitimate reports.

**Spoken answer**  
I’d make repeated delivery return the existing ticket ID and test a lost acknowledgment.

### 6.3 · Why does the classifier override a supervisor’s assignment?

**Likely root cause**  
An older prediction writes without checking row version.

**Debugging approach**  
Compare prediction input revision with manual assignment time.

**Solution**  
Use conditional updates and persist a manual lock until explicitly released.

**Alternative**  
Display predictions as suggestions only.

**Trade-off**  
Suggestions increase manual workload.

**Spoken answer**  
I’d give the supervisor’s newer decision priority and retain the stale prediction for analysis.

### 6.4 · Why do tickets miss SLAs while the queue looks short?

**Likely root cause**  
The timer starts after classification instead of first receipt.

**Debugging approach**  
Compare channel receipt time with timer creation and oldest pending age.

**Solution**  
Start an independent SLA timer at intake and carry the original timestamp through retries.

**Alternative**  
Pre-escalate jobs close to the service deadline.

**Trade-off**  
Early escalation can crowd out ordinary work.

**Spoken answer**  
I’d measure elapsed customer waiting time across every queue, including messages still waiting for classification.

### 6.5 · Why does a duplicate detector merge unrelated customer incidents?

**Likely root cause**  
Similar error text outweighs account and environment differences.

**Debugging approach**  
Inspect merge candidates, ownership boundaries and affected resource IDs.

**Solution**  
Require compatible tenant, environment and incident identifiers. Make merges reversible.

**Alternative**  
Recommend links without automatic merging.

**Trade-off**  
Human review reduces automation throughput.

**Spoken answer**  
I’d undo unsafe merges, audit visibility and keep similarity as a suggestion until the business keys agree.

### 6.6 · Why does the same ticket bounce between two teams?

**Likely root cause**  
Each team’s local model reclassifies without transfer history.

**Debugging approach**  
Trace the assignment sequence and reason codes.

**Solution**  
Cap automated transfers and assign a single escalation owner on cycles.

**Alternative**  
Create a shared specialist triage queue.

**Trade-off**  
The shared queue can become a bottleneck.

**Spoken answer**  
I’d detect the first repeated team pair and route it to a named resolver instead of continuing the loop.

### 6.7 · Why are attachment-only requests classified as empty?

**Likely root cause**  
Classification runs before attachment extraction completes.

**Debugging approach**  
Compare message timestamps with OCR completion and feature availability.

**Solution**  
Use an awaiting-evidence state and a bounded wait, while retaining the urgent path.

**Alternative**  
Route attachment-only messages directly to review.

**Trade-off**  
Review is slower for image-heavy customers.

**Spoken answer**  
I’d ensure missing features are explicit and prevent an incomplete ticket from becoming a confident low-priority prediction.

### 6.8 · Why does the monitoring chart show 100% ticket classification accuracy?

**Likely root cause**  
The predicted label is copied into the ground-truth field.

**Debugging approach**  
Inspect label lineage and distinguish predicted, assigned and independently verified outcomes.

**Solution**  
Store immutable predictions and separately reviewed final labels.

**Alternative**  
Use blinded sample audits.

**Trade-off**  
Audits need reviewer capacity.

**Spoken answer**  
I’d rebuild the evaluation set from independent resolutions and discard circular labels.

### 6.9 · Why does a backlog grow after adding classifier workers?

**Likely root cause**  
A hot queue partition contains most incoming events.

**Debugging approach**  
Compare per-partition lag and worker utilization.

**Solution**  
Use a higher-cardinality stable ticket key and migrate with ordered replay.

**Alternative**  
Give large tenants dedicated partitions.

**Trade-off**  
Dedicated capacity can sit idle.

**Spoken answer**  
I’d measure skew before adding compute and preserve ordering within each ticket.

### 6.10 · Why are closed tickets reopened by automated acknowledgment emails?

**Likely root cause**  
The intake layer treats automated replies as customer updates.

**Debugging approach**  
Check sender type, message ancestry and reopening rules.

**Solution**  
Suppress known automated acknowledgments and preserve genuine customer replies.

**Alternative**  
Require explicit reopen intent after closure.

**Trade-off**  
Explicit confirmation adds customer effort.

**Spoken answer**  
I’d test the whole email thread and make sure real follow-ups still reopen a case.

### 6.11 · Why did a new category disappear from reporting?

**Likely root cause**  
The UI, classifier and analytics jobs use incompatible taxonomy versions.

**Debugging approach**  
Compare emitted category IDs with dashboard lookup tables.

**Solution**  
Publish versioned mappings and support an explicit unknown bucket during migration.

**Alternative**  
Freeze taxonomy changes until all consumers upgrade.

**Trade-off**  
A release freeze delays new routing needs.

**Spoken answer**  
I’d prevent unknown labels from disappearing silently and reconcile totals against intake.

### 6.12 · Why do suggested replies mention details from another ticket?

**Likely root cause**  
The similar-case retriever ignores project visibility.

**Debugging approach**  
Inspect source ticket IDs and viewer access in a restricted test.

**Solution**  
Disable affected suggestions, investigate prior exposures and enforce permissions before reranking.

**Alternative**  
Use approved anonymized resolution articles.

**Trade-off**  
Curated articles may lag recent fixes.

**Spoken answer**  
I’d ensure the model sees only records the current agent may read and test restricted projects with identical symptoms.

### 6.13 · Why do night-shift tickets go to unavailable specialists?

**Likely root cause**  
The router trusts an outdated staffing cache.

**Debugging approach**  
Compare schedule versions, time zones and real presence at assignment.

**Solution**  
Apply current on-call and capacity checks before commit with an overflow queue.

**Alternative**  
Use a fixed regional rotation.

**Trade-off**  
Fixed rotations are simpler but less responsive to absences.

**Spoken answer**  
I’d replay shift changes and verify that each assignment has an available owner or an explicit fallback.

---

<a id="project-7"></a>

# 7. AI-powered e-commerce product catalogue

**Business requirements and success criteria**  
Increase publishable catalogue coverage without inventing claims, changing prices or mixing supplier inventory.

**Functional scope**  
Convert supplier feeds into searchable, multilingual and reviewable listings. Preserve verified facts, legal claims and variants. Support publication, rollback and rapid inventory changes. Measure approved listings per editor hour and product return causes.

**Technical requirements and service objectives**  
p95 update acceptance under 500 ms. Target 95% of ordinary enrichments within ten minutes and p95 storefront search below 300 ms. Price and checkout eligibility must come from current authoritative services.

**Technology stack**  
Python feed workers, PostgreSQL, Kafka, object storage, OpenSearch, a schema-constrained model and a merchandising UI.

**Selection and trade-offs**  
PostgreSQL preserves versioned facts, Kafka supports multiple projections, object storage retains supplier inputs and OpenSearch serves hybrid search. Use a small structured-output model before expensive editorial review. A simpler SQL search fits a limited inventory.

**Workload assumption**  
1,500,000 product updates/day, 90/s at a sustained peak and 3 seconds mean lifetime. Estimated in-flight work at that load is 270. The illustrative availability or timely completion target is 99.9%.

## Architecture

```mermaid
flowchart LR
    A["Supplier feed"]
    B["Normalizer"]
    C["Attribute ledger"]
    D["Merchant review"]
    E["Enrichment jobs"]
    F["Claim validator"]
    G["Search index"]
    H["Storefront"]
    A --> B --> C --> D
    E --> F --> G --> H
    C -->|verified inputs| E
```

[Editable Mermaid diagram](project_diagrams/project-07.mmd)

## API design

- `POST /feeds {merchant_id,object_ref} → 202 {batch_id}`
- `PATCH /variants/{id} with If-Match → 200 {revision}`
- `POST /listings/{id}/publish {approved_rev} → 202`
- `GET /catalogue/search?q=boots → 200 {items,cursor}`

## Database design

```text
product(id PK,brand,model_ref)
variant(id PK,product_id FK,merchant_sku,attributes_rev)
fact(variant_id,field,value,source_rev,override_owner)
listing(variant_id,locale,rev,state,copy_ref,PK(variant_id,locale,rev))
publication(event_id PK,listing_ref,index_rev)
```

### End-to-end workflow

Normalize supplier rows to canonical products and variants. Resolve identifiers, retain per-field evidence and queue only changed attributes for generation. The validator checks claims and routes exceptions to merchants. Publish approved content to search. Join price and stock at read time.

### Implementation sequence

Build a normalized product information model with verified field provenance. Import one supplier, add variant matching and enforce manual override rules. Generate copy into a draft, validate every claim and publish by revision. Add locale and category expansion only after review thresholds hold.

### State transitions and data integrity

Canonicalize units and enforce field ownership before generation. Require a structured output for description, facts and evidence references. Reject unsupported claims and prevent generated prices. Publish the reviewed revision through an outbox.

### Background processing

Partition by merchant and variant. Coalesce redundant feed updates, batch independent translations and isolate invalid rows. Inventory updates bypass generative queues.

### Security and authorization

Authenticate suppliers with scoped identities, validate file content and limit external links. Separate author and approval rights for restricted claims. Sanitize rich descriptions before display.

### Isolation and data boundaries

Separate private supplier costs from public catalogue projections. Merchant administrators can edit only their own records. Keep unpublished variants out of shared search.

### Caching

Cache approved copy by SKU, locale and revision. Refresh availability and current price from the transactional services and revalidate at checkout.

### Admission controls

Apply merchant feed quotas, batch size limits, per-language inference budgets and independent search capacity.

### Error handling and recovery

If generation fails, preserve the last eligible approved listing or display verified facts only. Stop serving a recalled variant even when the text cache is healthy.

### Test strategy

Test SKU collisions, stale promotions, unit conversion, unsupported claims, repeated feed delivery and withdrawn items. Review changes in returns as well as conversion.

### Failure drill

Replay the same supplier batch with a changed export timestamp and one genuine variant change. Expect only the changed variant to regenerate. Verify a manual correction survives and an expired discount never appears in generated text.

### Deployment and rollback

Separate batch enrichment from storefront reads. Publish a shadow catalogue and switch search aliases by category. Keep the authoritative inventory service outside model control.

### Production monitoring

Track searchable delay, unsupported claim rejection, stale price exposure, missing variants, zero-result rate and returns attributed to incorrect copy.

### Scaling

At 90 updates/s and 30% material changes, only 27 updates/s require enrichment. With three locales, budget up to 81 generation tasks/s before batching and translation reuse.

### Cost optimization

Compare normalized business fields, reuse existing translations for unchanged values and generate only factual copy requiring editing. Monitor cost per published variant.

**References** · [OWASP prompt injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) · [Transactional outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html)

<a id="incidents-7"></a>

## Troubleshooting interviews

### 7.1 · Why does a generated listing claim a product is waterproof?

**Likely root cause**  
The writer inferred a feature from related products.

**Debugging approach**  
Compare every generated attribute with verified supplier fields and certificates.

**Solution**  
Allow only supported claims and reject unverified certifications before publication.

**Alternative**  
Use templates for regulated attributes.

**Trade-off**  
Templates restrict marketing creativity.

**Spoken answer**  
I’d remove the claim immediately and require a source for every factual attribute that reaches a customer.

### 7.2 · Why do customers see an incorrect catalogue price?

**Likely root cause**  
An old generated description embeds a promotional price.

**Debugging approach**  
Compare rendered text, active promotion windows and pricing API results.

**Solution**  
Keep prices outside generation and populate them at read time from the pricing service.

**Alternative**  
Write short-lived rendered pages with event invalidation.

**Trade-off**  
Event lag can expose stale promotions.

**Spoken answer**  
I’d make the pricing service authoritative and confirm checkout revalidates the displayed amount.

### 7.3 · Why does a red shoe display the blue variant’s image?

**Likely root cause**  
The media join uses parent product ID only.

**Debugging approach**  
Trace SKU, variant attributes and image assignment through publication.

**Solution**  
Require variant-specific asset mapping and validate color and size relationships.

**Alternative**  
Show a parent-level image labeled illustrative.

**Trade-off**  
Generic imagery reduces buying confidence.

**Spoken answer**  
I’d test the complete variant matrix and block inconsistent image associations before publishing.

### 7.4 · Why are similar but different models merged as one product?

**Likely root cause**  
Title similarity dominates manufacturer part numbers.

**Debugging approach**  
Review false merges by brand, edition and model number.

**Solution**  
Use verified identifiers and compatibility constraints before fuzzy linking.

**Alternative**  
Queue uncertain matches for merchandising review.

**Trade-off**  
Manual review increases catalogue ingestion time.

**Spoken answer**  
I’d split incorrect merges and preserve existing order references while repairing the catalogue identity map.

### 7.5 · Why do search users miss products with abbreviations?

**Likely root cause**  
Supplier acronyms and customer terms rarely overlap.

**Debugging approach**  
Compare no-result queries with clicked products and synonym coverage.

**Solution**  
Build approved category-specific synonyms and combine keyword search with embeddings.

**Alternative**  
Expand queries using a small model.

**Trade-off**  
Dynamic expansion can add irrelevant meanings and delay.

**Spoken answer**  
I’d validate abbreviations per category because the same acronym can mean different products.

### 7.6 · Why does an out-of-stock item keep appearing in recommendations?

**Likely root cause**  
Stock availability is frozen inside a nightly candidate list.

**Debugging approach**  
Compare recommendation snapshot age with current warehouse inventory.

**Solution**  
Filter candidates using live regional availability and refill from eligible results.

**Alternative**  
Refresh popular candidate lists more frequently.

**Trade-off**  
Frequent refresh adds compute and cannot eliminate update races.

**Spoken answer**  
I’d separate relevance scoring from sellability and recheck stock at checkout.

### 7.7 · Why does translation change product dimensions?

**Likely root cause**  
A localized description substitutes units without converting values.

**Debugging approach**  
Compare structured dimensions, locale and rendered numerical text.

**Solution**  
Normalize to canonical units and use tested conversion and formatting functions.

**Alternative**  
Show original units alongside localized values.

**Trade-off**  
Dual display takes more space.

**Spoken answer**  
I’d keep numerical conversion outside the model and test decimal separators and rounding by locale.

### 7.8 · Why is catalogue generation producing near-identical SEO copy?

**Likely root cause**  
A single generic prompt ignores product-specific differentiators.

**Debugging approach**  
Cluster duplicate descriptions and inspect supplied attributes.

**Solution**  
Generate from category-specific verified differentiators and run duplicate checks.

**Alternative**  
Use short structured fact sheets.

**Trade-off**  
Fact sheets are consistent but less expressive.

**Spoken answer**  
I’d measure useful attribute coverage along with uniqueness so novelty never rewards invented features.

### 7.9 · Why do new sellers receive almost no exposure?

**Likely root cause**  
The ranking model requires historical purchase signals.

**Debugging approach**  
Compare impressions by listing age after controlling for availability and relevance.

**Solution**  
Use content-based candidates and bounded exploration for eligible new products.

**Alternative**  
Create a separate new-arrivals section.

**Trade-off**  
Exploration can reduce short-term conversion.

**Spoken answer**  
I’d test cold-start exposure with a controlled cohort and track retention and returns alongside clicks.

### 7.10 · Why do prohibited supplier claims bypass listing review?

**Likely root cause**  
Only the main description is screened while translated fields publish directly.

**Debugging approach**  
Trace each locale and attribute through approval records.

**Solution**  
Require a policy verdict for the exact final revision in every exposed field.

**Alternative**  
Restrict publication to reviewed locales.

**Trade-off**  
Restricting coverage slows international rollout.

**Spoken answer**  
I’d move validation to the final publication boundary and invalidate approval whenever any public field changes.

### 7.11 · Why does a supplier feed overwrite manually corrected attributes?

**Likely root cause**  
The importer applies last-write-wins to every field.

**Debugging approach**  
Review field provenance, override flags and timestamps.

**Solution**  
Maintain per-field source precedence and require review to clear overrides.

**Alternative**  
Fork corrected records into a curated catalogue.

**Trade-off**  
Forks complicate synchronization.

**Spoken answer**  
I’d preserve the human override and surface contradictory updates instead of silently discarding either source.

### 7.12 · Why is a newly published item searchable but missing from category pages?

**Likely root cause**  
The category projection failed after the product transaction committed.

**Debugging approach**  
Compare source, search and navigation revision watermarks.

**Solution**  
Use an outbox and replay idempotent category updates with reconciliation.

**Alternative**  
Read categories directly from the catalogue database.

**Trade-off**  
Direct queries can add read pressure.

**Spoken answer**  
I’d identify the missing projection and replay just that revision, then add a consistency check across customer surfaces.

### 7.13 · Why does nightly enrichment cost spike after a tiny feed update?

**Likely root cause**  
A changing export timestamp invalidates every product fingerprint.

**Debugging approach**  
Compare the content fields used for change detection against actual edited records.

**Solution**  
Hash normalized business inputs and model version, excluding transport metadata.

**Alternative**  
Regenerate only categories marked changed.

**Trade-off**  
Category-wide refresh still repeats unchanged work.

**Spoken answer**  
I’d count meaningful changes versus generation calls and test an identical feed with a new timestamp.

---

<a id="project-8"></a>

# 8. AI healthcare report generation system

**Business requirements and success criteria**  
Reduce routine drafting burden while keeping source accuracy and qualified clinical oversight central. Measure correction workload and source omissions instead of optimizing output volume alone.

**Functional scope**  
Assist authorized clinical staff with traceable drafts from documented observations. Preserve source qualifiers and measurements, show evidence and support corrections. Exclude independent diagnosis, treatment decisions and autonomous release. Keep ordinary clinical review and escalation available throughout outages.

**Technical requirements and service objectives**  
Target p95 draft preparation under 60 seconds for supported inputs. Require complete patient and encounter binding, source provenance and authorized sign-off for release. Measure clinician review separately. These are proposed product controls subject to clinical and regulatory validation.

**Technology stack**  
Institution-approved clinical integration adapter, secure structured database, encrypted artifact storage, controlled model endpoint and clinician review application.

**Selection and trade-offs**  
Use the institution’s supported FHIR profile or HL7 adapter, PostgreSQL for draft state, encrypted object storage for approved artifacts and an approved model endpoint. A deterministic template is preferable when free-text synthesis has no validated benefit.

**Workload assumption**  
12,000 drafts/day, 2/s at a sustained peak and 20 seconds mean lifetime. Estimated in-flight work at that load is 40. The illustrative availability or timely completion target is 99.9%.

## Architecture

```mermaid
flowchart LR
    A["Clinical system"]
    B["Identity checks"]
    C["Evidence bundle"]
    D["Draft engine"]
    E["Clinical review"]
    F["Attestation"]
    G["EHR adapter"]
    H["Audit events"]
    A --> B --> C --> D
    E --> F --> G --> H
    D -->|draft only| E
```

[Editable Mermaid diagram](project_diagrams/project-08.mmd)

## API design

- `POST /drafts {encounter_ref,source_versions} → 202 {draft_id}`
- `GET /drafts/{id} → 200 {sections,evidence,status}`
- `PATCH /drafts/{id} with If-Match → revised draft`
- `POST /drafts/{id}/attest {revision} → 202 {publication_id}`

## Database design

```text
encounter(id PK,org,patient_ref,source_ref)
source(id PK,encounter_id FK,revision,status,secure_ref)
draft(id PK,encounter_id FK,revision,state)
evidence(draft_id,revision,section,source_id FK,source_path)
attestation(id PK,draft_id,revision,signer_ref,at)
publication(id PK,attestation_id UNIQUE,receipt)
```

### End-to-end workflow

A read-only adapter retrieves authorized source observations and report status. Verify organization, patient, encounter and revision. Assemble structured facts with units and flags. Draft only documented content. A clinician compares the draft with originals and signs an exact revision. A separate publisher records the verified result.

### Implementation sequence

Begin with synthetic data and a single approved template. Map source statuses, identities and measurement fields with clinical owners. Establish a template-only baseline. Add constrained drafts in a segregated review environment, validate by site and require documented clinical and governance approval before any limited rollout.

### State transitions and data integrity

Use pending → validated → draft → reviewed → signed → published. Reject cross-encounter evidence and unknown units. Compare required findings and qualifiers with source data. Require review again after material edits. Amend signed records through the clinical system’s correction process.

### Background processing

Queue opaque encounter references only. Deduplicate by encounter and source revision set. Process amendments with priority. Use an outbox for authorized publishing and reconcile downstream acknowledgments.

### Security and authorization

Use institutional identity, least privilege, purpose and assignment checks, approved processing boundaries, encryption, audited access and minimal logs. Assess applicable privacy, health software and regulatory obligations with qualified owners before clinical use.

### Isolation and data boundaries

Separate facility and organization namespaces, storage permissions and keys. Validate patient and encounter scope on every read, review and export. Keep production records out of general evaluation environments.

### Caching

Reuse approved templates by revision. Avoid shared patient-answer caches. If a private draft must be cached, bind it to current authorization and source versions with revocation and expiry.

### Admission controls

Limit generation by clinical unit and queue depth. Isolate draft workload from the clinical source system. Preserve the existing critical-result communication channel independently.

### Error handling and recovery

On missing observations, mismatch or model failure, hold automation and let qualified staff use the original reporting workflow. Never silently substitute values or switch to an unapproved model provider.

### Test strategy

Use independent clinical reviewers for source fidelity, omissions and qualifiers. Measure overrides and subgroup performance. No automated benchmark alone establishes readiness for patient care.

### Failure drill

Use synthetic records to test two patients with similar identifiers, an amended report, an unresolved unit, an omitted flagged finding and a revoked signer. Require zero cross-record references and zero unsigned publications. Clinical owners must validate any proposed live workflow.

### Deployment and rollback

Keep development and clinical environments separate. Validate with authorized reviewers in shadow mode. Require formal site-specific release criteria and a tested switch back to the original clinical process.

### Production monitoring

Track missing source fields, numeric and negation mismatches, revision conflicts, clinician corrections and unsigned release attempts. Review by site and template with clinical leads. Do not log identifiable text as a metric.

### Scaling

At two drafts/s and 20 seconds average, roughly 40 draft jobs are in flight. At 12,000 drafts/day and a hypothetical four minutes of review each, workload is 800 reviewer-hours/day. Plan staffing separately.

### Cost optimization

Use deterministic assembly for values and headings. Restrict generation to approved narrative sections. Evaluate cost per reviewed report together with correction burden and safety outcomes.

**References** · [WHO · AI ethics and governance in health](https://www.who.int/publications/i/item/9789240084759) · [HHS · HIPAA Security Rule](https://www.hhs.gov/hipaa/for-professionals/security/laws-regulations/index.html) · [HL7 FHIR R4 · DiagnosticReport](https://hl7.org/fhir/R4/diagnosticreport.html) · [NIST GenAI Profile](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence)

<a id="incidents-8"></a>

## Troubleshooting interviews

### 8.1 · Why does a draft contain information from the wrong patient?

**Likely root cause**  
An encounter join uses a local record number without its assigning organization.

**Debugging approach**  
Stop affected draft access and compare patient, encounter, source system and document lineage under incident controls.

**Solution**  
Quarantine related drafts, notify clinical and privacy leads and enforce verified composite identity before processing.

**Alternative**  
Require staff to confirm the encounter before generation.

**Trade-off**  
Manual selection still needs independent matching.

**Spoken answer**  
I’d treat this as a safety and privacy incident. I’d stop distribution and require clinical review of every affected draft.

### 8.2 · Why does a draft omit a source finding marked critical?

**Likely root cause**  
Summarization truncates the final page.

**Debugging approach**  
Compare the source’s structured flags and required sections with the draft evidence map.

**Solution**  
Block release on missing required findings and route the source to the responsible clinician through existing procedures.

**Alternative**  
Use a fixed structured reporting template.

**Trade-off**  
Templates reduce flexibility for narrative context.

**Spoken answer**  
I’d preserve the existing clinical escalation path independently of generation. The draft cannot replace the source review.

### 8.3 · Why does the text reverse a negated observation?

**Likely root cause**  
The extractor separates a qualifier from its finding.

**Debugging approach**  
Compare the exact source sentence and structured representation with a clinician reviewer.

**Solution**  
Keep negation and uncertainty attached to the observation and flag any unsupported change.

**Alternative**  
Quote the source passage verbatim where permitted.

**Trade-off**  
Quotations may be harder to read but preserve wording.

**Spoken answer**  
I’d withhold the affected draft and require review of polarity changes before sign-off.

### 8.4 · Why is the displayed unit different from the laboratory record?

**Likely root cause**  
The formatter assumes a default unit when the feed uses another code.

**Debugging approach**  
Inspect original quantity, unit, source reference interval and rendered value.

**Solution**  
Preserve source values and units together. Hold unresolved mappings for qualified review.

**Alternative**  
Display the original structured observation without transformation.

**Trade-off**  
Source formatting can vary across facilities.

**Spoken answer**  
I’d prevent the model from converting measurements and require a verified source match for every numeric field.

### 8.5 · Why are preliminary results treated as final?

**Likely root cause**  
The interface drops source status during ingestion.

**Debugging approach**  
Compare report status and revision with the draft-generation event.

**Solution**  
Restrict the finalization workflow to appropriate verified source statuses and visibly label drafts.

**Alternative**  
Delay drafting until all required sources are final.

**Trade-off**  
Waiting can reduce early workflow assistance.

**Spoken answer**  
I’d preserve source status through every transformation and require the clinician to review the current signed source.

### 8.6 · Why does a corrected result leave an old draft in the review queue?

**Likely root cause**  
The amendment event updates only the source table.

**Debugging approach**  
Trace the amendment through draft dependencies and reviewer notifications.

**Solution**  
Invalidate dependent drafts, surface the amendment and initiate the approved correction workflow for previously signed records.

**Alternative**  
Regenerate all unsigned drafts for that encounter.

**Trade-off**  
Broad regeneration creates additional review load.

**Spoken answer**  
I’d preserve signed history, flag the correction and let the authorized clinical process determine any amendment.

### 8.7 · Why does an unsupported diagnosis appear in the report?

**Likely root cause**  
The prompt asks for interpretations beyond documented observations.

**Debugging approach**  
Review each statement against the source record with the clinical owner.

**Solution**  
Restrict generation to source-grounded drafting and block unsupported interpretive additions.

**Alternative**  
Use deterministic section assembly only.

**Trade-off**  
Less synthesis can leave more editing for clinicians.

**Spoken answer**  
I’d remove the unsupported statement and constrain the system to drafting documented facts for clinician approval.

### 8.8 · Why are two visits combined into one report?

**Likely root cause**  
The retriever searches the whole patient timeline without encounter constraints.

**Debugging approach**  
Compare observation times, ordering encounter and referenced report IDs.

**Solution**  
Use encounter-scoped retrieval and explicitly labeled historical comparisons only when authorized.

**Alternative**  
Disable historical context initially.

**Trade-off**  
The first release offers less longitudinal context.

**Spoken answer**  
I’d require each sentence to resolve to the intended encounter and keep unrelated history outside the draft.

### 8.9 · Why are patient identifiers visible in monitoring traces?

**Likely root cause**  
A callback exports raw model input on exceptions.

**Debugging approach**  
Stop that export and trace synthetic markers across restricted logs and vendor destinations.

**Solution**  
Contain the incident, involve privacy responders and switch to allowlisted metadata before export.

**Alternative**  
Keep sensitive debugging inside a separately controlled review environment.

**Trade-off**  
Restricted diagnostics require more operational planning.

**Spoken answer**  
I’d minimize collection at the source and verify failure paths as carefully as successful requests.

### 8.10 · Why are clinician edits overwritten when the model finishes late?

**Likely root cause**  
A background job replaces the latest draft without checking revision.

**Debugging approach**  
Compare the reviewer’s saved revision with the generation job’s base version.

**Solution**  
Require compare-and-swap updates and present late output as a separate proposed diff.

**Alternative**  
Lock editing until generation ends.

**Trade-off**  
Locks delay clinicians during slow runs.

**Spoken answer**  
I’d preserve the clinician’s edits and make any late automated change an explicit review decision.

### 8.11 · Why does the model underperform for one hospital?

**Likely root cause**  
Its report templates and terminology differ from the validation cohort.

**Debugging approach**  
Review site-stratified omissions and extraction failures using approved local examples.

**Solution**  
Validate site-specific mappings and keep unsupported formats in manual processing.

**Alternative**  
Limit deployment to validated sites.

**Trade-off**  
Narrower coverage reduces reach but limits unresolved risk.

**Spoken answer**  
I’d halt expansion at the affected site and ask clinical reviewers to validate its actual document formats before release.

### 8.12 · Why can a former care-team member still open a draft?

**Likely root cause**  
A cached assignment survives a change in access rights.

**Debugging approach**  
Compare authoritative assignments, recorded access purpose and cached authorization versions.

**Solution**  
Revoke stale access, review affected reads and authorize each open or export against current policy.

**Alternative**  
Disable caching of high-sensitivity access decisions.

**Trade-off**  
Live policy checks add latency and dependence on identity systems.

**Spoken answer**  
I’d contain the access issue first and verify revocation using both an open session and a fresh request.

### 8.13 · Why does an unsigned draft reach the patient portal?

**Likely root cause**  
The export worker checks document existence rather than attestation.

**Debugging approach**  
Audit the publication event and the signer, revision and approval record.

**Solution**  
Suspend automated publication, review affected disclosures and require a valid authorized signature for that exact revision.

**Alternative**  
Use a separate clinician-controlled publishing application.

**Trade-off**  
An extra system adds integration work but strengthens separation.

**Spoken answer**  
I’d enforce a hard release barrier. Generated content must stay a draft until an authorized clinician signs the matching version.

---

<a id="project-9"></a>

# 9. AI voice assistant

**Business requirements and success criteria**  
Complete spoken requests with low delay, reliable interruption and a safe transition to staff when clarity is poor.

**Functional scope**  
Provide live two-way voice, partial captions, interruption, spoken replies, authenticated account actions and warm transfer. Support a text fallback and user-controlled recording preferences.

**Technical requirements and service objectives**  
p95 end-of-speech to first playable audio under 1.2 s for simple turns and p95 interruption cutoff under 200 ms at the client. Track calls established and completed without platform failure.

**Technology stack**  
WebRTC gateway, streaming ASR and TTS, a dialogue model, Redis session state, PostgreSQL receipts and telephony integration.

**Selection and trade-offs**  
WebRTC provides real-time media transport and congestion handling. A WebSocket audio bridge is simpler for some telephony gateways but needs more playout logic. Cascaded speech components improve auditability at the cost of extra stages.

**Workload assumption**  
180,000 calls/day, 8/s at a sustained peak and 240 seconds mean lifetime. Estimated in-flight work at that load is 1920. The illustrative availability or timely completion target is 99.95%.

## Architecture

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

[Editable Mermaid diagram](project_diagrams/project-09.mmd)

## API design

- `POST /v1/calls {locale} → 201 {call_id,signaling_url}`
- `WebRTC audio plus signaling events {turn_id,seq,type}`
- `POST /v1/calls/{id}/transfer {reason_code} → 202 {handoff_id}`

## Database design

```text
call_session(id PK,subject,region,consent,state)
turn(call_id FK,epoch,final_text_ref,state,PK(call_id,epoch))
audio_event(call_id FK,epoch,seq,kind,at)
handoff(id PK,call_id FK,status)
```

### End-to-end workflow

WebRTC edge manages jitter and audio transport. ASR produces partial and final transcripts. Dialogue engine commits final turns, validates permitted actions and streams short phrases to synthesis. Playback gate sends audio back to the client and rejects outdated turn IDs.

### Implementation sequence

Build a text-only task service and test its action contracts. Add streaming transcription and speech synthesis around it. Introduce turn epochs, interruption handling and consent controls. Validate media loss and secure handoff before enabling account writes.

### State transitions and data integrity

Increment the turn epoch when speech interrupts playback. Cancel old synthesis and model generation, discard late frames and flush the client buffer. Only a confirmed final transcript can initiate a consequential operation.

### Background processing

Keep live frames off a general work queue. Use short bounded jitter buffers and backpressure. Publish permitted turn summaries and quality metrics asynchronously. Transfer jobs carry minimal verified context.

### Security and authorization

Issue short-lived session credentials, protect media transport and require additional identity checks for account changes. A voice match alone cannot authorize sensitive actions. Honor consent and retention choices.

### Isolation and data boundaries

Route media to approved regions and partition call state by customer organization. Restrict recordings to assigned roles with separate encryption access.

### Caching

Cache approved generic audio by locale, voice and script version. Never reuse personalized audio between callers. Keep only the active session context in fast storage.

### Admission controls

Limit concurrent calls by account and region, enforce maximum silence and session durations, and cap speech synthesis seconds per minute of active use.

### Error handling and recovery

If synthesis fails, show text or connect to a human. If ASR confidence is low, request clarification. On media reconnection restore the last committed turn and recheck pending actions.

### Test strategy

Replay interruptions, noisy audio, number ambiguity and transfer events. Measure time to first playable audio, cutoff time and task completion across speaking styles.

### Failure drill

A 300 ms delay hits synthesis. The nominal 1.2-second budget becomes 1.5 seconds. Measure whether earlier phrase boundaries improve the joint tail. During interruption, inject old audio frames and verify the playback epoch drops them.

### Deployment and rollback

Deploy media nodes near callers with region-pinned routing and dedicated speech pools. Drain active calls before upgrades. Keep a non-generative human transfer path.

### Production monitoring

Allocate 250 ms endpoint detection, 180 ms ASR finalization, 350 ms model start, 220 ms synthesis and 200 ms transport/playout. Measure the joint p95 directly. Track interruption lag and transcript corrections.

### Scaling

At 1,920 active calls and 24 kbit/s in each direction, payload traffic is about 92.16 Mbit/s before protocol overhead. Scale media nodes by active streams and speech workers by talking time.

### Cost optimization

Use silence detection, short responses and cached greetings. Balance aggressive endpoint detection against interruptions of slow speakers. Measure cost per successfully resolved call.

**References** · [OWASP authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) · [WebRTC](https://www.w3.org/TR/webrtc/)

<a id="incidents-9"></a>

## Troubleshooting interviews

### 9.1 · Why does the assistant keep speaking after the caller interrupts?

**Likely root cause**  
Buffered audio outlives the cancelled generation.

**Debugging approach**  
Compare interruption time, cancellation receipt and the last frame played.

**Solution**  
Increment the turn epoch, cancel synthesis and discard old frames in the client.

**Alternative**  
Use explicit push-to-talk turns.

**Trade-off**  
Push-to-talk is simpler but less conversational.

**Spoken answer**  
I’d measure actual playback cutoff. Stopping the model alone cannot clear audio already queued on the device.

### 9.2 · Why does the assistant respond before the caller finishes?

**Likely root cause**  
Silence detection mistakes natural pauses for a completed turn.

**Debugging approach**  
Replay consented utterances with pause timestamps across speaking styles.

**Solution**  
Tune endpointing using pause and recognition stability signals.

**Alternative**  
Require a manual end-of-turn signal.

**Trade-off**  
Waiting longer improves completeness but increases perceived delay.

**Spoken answer**  
I’d compare premature cutoffs and response delay together instead of minimizing silence at any cost.

### 9.3 · Why are callers waiting five seconds before hearing a reply?

**Likely root cause**  
The pipeline waits for full text before starting speech synthesis.

**Debugging approach**  
Measure end-of-speech, final transcript, first token, first audio packet and playback.

**Solution**  
Stream complete short phrases to synthesis after required safety checks.

**Alternative**  
Use approved prerecorded responses for common intents.

**Trade-off**  
Short phrases reduce delay but can sound less natural.

**Spoken answer**  
I’d find the longest interval on the actual critical path and optimize time to playable speech.

### 9.4 · Why does the assistant hear its own voice?

**Likely root cause**  
Speaker output re-enters the microphone and triggers recognition.

**Debugging approach**  
Compare incoming audio activity with outbound playback on affected devices.

**Solution**  
Enable appropriate echo cancellation and test double-talk scenarios.

**Alternative**  
Switch affected devices to half-duplex mode.

**Trade-off**  
Half-duplex prevents natural interruption.

**Spoken answer**  
I’d verify the acoustic path before changing transcription models and ensure users can still interrupt naturally.

### 9.5 · Why do callers hear missing syllables on mobile networks?

**Likely root cause**  
Network jitter exceeds the current playout buffer.

**Debugging approach**  
Compare packet loss, late arrivals and buffer underruns by network type.

**Solution**  
Use adaptive buffering and suitable codec resilience within latency limits.

**Alternative**  
Offer text fallback on unstable links.

**Trade-off**  
Larger buffers increase interaction delay.

**Spoken answer**  
I’d tune for intelligibility and response time together and validate on recorded network conditions.

### 9.6 · Why does a spoken account number select the wrong order?

**Likely root cause**  
Speech recognition drops or substitutes a digit.

**Debugging approach**  
Compare final transcript and confirmation events with the authorized record selection.

**Solution**  
Require explicit confirmation through a secure masked interface before consequential actions.

**Alternative**  
Use an authenticated keypad flow.

**Trade-off**  
Keypad input interrupts free speech.

**Spoken answer**  
I’d avoid acting on a guessed identifier and give the caller a private way to confirm the correct order.

### 9.7 · Why do account changes occur twice after a call reconnects?

**Likely root cause**  
A reconnect replays a final transcript as a new turn.

**Debugging approach**  
Compare original turn identity, connection IDs and business receipts.

**Solution**  
Persist turn and operation IDs beyond the media session and reconcile before execution.

**Alternative**  
Disable writes on resumed calls until renewed confirmation.

**Trade-off**  
Renewal adds friction for callers with poor connectivity.

**Spoken answer**  
I’d resume the conversation separately from the transaction and verify the previous effect before allowing another.

### 9.8 · Why does the system struggle with one accent despite low overall word error rate?

**Likely root cause**  
Aggregate recognition metrics hide a subgroup’s entity errors.

**Debugging approach**  
Measure intent, entity and task completion by consented language and accent samples.

**Solution**  
Evaluate alternative recognition settings and clarify uncertain entities with accessible fallback.

**Alternative**  
Provide direct human transfer for low-confidence cases.

**Trade-off**  
Transfer capacity and wait times can differ by language.

**Spoken answer**  
I’d prioritize whether users complete the task correctly and review errors on names and identifiers separately.

### 9.9 · Why does a live call switch languages halfway through?

**Likely root cause**  
Short proper nouns trigger repeated language detection.

**Debugging approach**  
Compare language decisions and confidence across turns.

**Solution**  
Retain the confirmed session language until a sustained change or explicit request.

**Alternative**  
Ask users to select a language at entry.

**Trade-off**  
An explicit menu slows the opening turn.

**Spoken answer**  
I’d separate language preference from momentary recognition and test code-switching cases deliberately.

### 9.10 · Why does a transfer drop the verified customer context?

**Likely root cause**  
The telephony provider creates a new call identifier.

**Debugging approach**  
Inspect transfer events and the mapping between call legs and business case IDs.

**Solution**  
Use a short-lived handoff reference bound to the receiving team and current authorization.

**Alternative**  
Require full reauthentication on transfer.

**Trade-off**  
Reauthentication adds inconvenience but limits context exposure.

**Spoken answer**  
I’d carry the minimum authorized case state across call legs and recheck sensitive permissions.

### 9.11 · Why do recorded calls continue after consent is withdrawn?

**Likely root cause**  
Recorder control is separate from transcript settings.

**Debugging approach**  
Compare consent timestamps with recording and storage events.

**Solution**  
Stop recording and downstream capture at the enforced media boundary and review affected material under policy.

**Alternative**  
Disable recording by default for the entire route.

**Trade-off**  
Less recorded data reduces retrospective quality review.

**Spoken answer**  
I’d confirm the last persisted frame and ensure every downstream consumer honors the same consent state.

### 9.12 · Why does the assistant announce success while the backend is still processing?

**Likely root cause**  
Speech synthesis is triggered on provisional model text.

**Debugging approach**  
Compare first spoken confirmation with the actual receipt timestamp.

**Solution**  
Allow only verified state templates for irreversible actions and announce pending status otherwise.

**Alternative**  
Play a neutral waiting message until confirmation.

**Trade-off**  
Waiting adds latency but prevents false assurance.

**Spoken answer**  
I’d stream conversational content early while keeping business confirmations behind the receipt check.

### 9.13 · Why do long calls exhaust context and lose the original request?

**Likely root cause**  
Every partial hypothesis is retained as a full turn.

**Debugging approach**  
Inspect history for repeated interim transcripts and measure token contribution.

**Solution**  
Commit only finalized turns and maintain a versioned summary of confirmed facts.

**Alternative**  
Limit calls and transfer long sessions to staff.

**Trade-off**  
Summaries can omit details and need verification.

**Spoken answer**  
I’d preserve explicit commitments and open tasks separately from the compressed conversation.

---

<a id="project-10"></a>

# 10. AI coding assistant

**Business requirements and success criteria**  
Reduce developer effort without leaking repository data or introducing unreviewed changes.

**Functional scope**  
Provide inline completions, repository Q&A and reviewable patches inside an IDE. Respect repository permissions and unsaved edits. Require explicit approval before applying code or running tests.

**Technical requirements and service objectives**  
p95 first suggestion under 700 ms for short completions and p95 patch preview under 15 s. Exclude intentionally cancelled edits from availability and report their rate separately.

**Technology stack**  
IDE extension, Python API, incremental parser, code search index, model endpoint and short-lived isolated test runners.

**Selection and trade-offs**  
Incremental syntax parsing and a symbol index improve exact code navigation. Embeddings help semantic questions. A purely local model improves data locality but may reduce capability on constrained laptops.

**Workload assumption**  
12,000,000 completion requests/day, 500/s at a sustained peak and 0.8 seconds mean lifetime. Estimated in-flight work at that load is 400. The illustrative availability or timely completion target is 99.9%.

## Architecture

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

[Editable Mermaid diagram](project_diagrams/project-10.mmd)

## API design

- `POST /v1/completions {repo_id,commit,buffer_rev,cursor,context} → 200 {suggestion,buffer_rev}`
- `POST /v1/patches {repo_id,base_sha,task} → 202 {patch_id}`
- `GET /v1/patches/{id} → 200 {diff,checks}`

## Database design

```text
repository(id PK,installation_id,acl_epoch)
snapshot(repo_id FK,commit_id,index_version,state)
symbol(repo_id FK,commit_id,path,span,content_ref)
patch(id PK,base_sha,diff_ref,validation_state)
```

### End-to-end workflow

Extension debounces edits and sends a buffer revision, permitted prefix and suffix. Gateway authenticates repository access. Packer combines local changes with symbol references from the current commit. Model returns a suggestion tagged with the original buffer revision.

### Implementation sequence

Start with local context and inline completions. Add a permission-aware symbol index and versioned repository retrieval. Generate proposed diffs against a fixed commit, then introduce isolated tests with no inherited credentials. Evaluate on held-out repositories and later commits.

### State transitions and data integrity

Bind completions to document revision and cursor. Discard stale results rather than replacing newer edits. For patches, require a matching base commit, explicit diff review and a separately authorized isolated test job.

### Background processing

Consume verified Git events, coalesce superseded commits and rebuild changed symbols plus affected references. Use a low-latency lane for completion and a separate pool for patch generation and test runs.

### Security and authorization

Authenticate the user and installed repository integration. Recheck file access, exclude secret-bearing paths and scan context before egress. Run approved tests in disposable environments without inherited credentials.

### Isolation and data boundaries

Partition indexes and caches by organization, repository and visibility scope. A fork or private module does not inherit the parent’s data permissions automatically.

### Caching

Reuse immutable symbol results by commit, parser and ACL epoch. Keep unsaved buffers ephemeral. Cache common model prefixes only inside the permitted boundary.

### Admission controls

One active completion per editor buffer. Cancel older requests on typing and throttle by user and organization tokens. Keep patch workloads out of the completion budget.

### Error handling and recovery

When indexing lags, use authorized local context with a freshness warning. If model access fails, return no suggestion without blocking the editor. Never apply a patch to a changed base automatically.

### Test strategy

Replay stale editor responses, dependency version changes and private forks. Run hidden contract tests on proposed changes and measure retained edits and review defects.

### Failure drill

During a force-push the index still points at the old branch. Revoke stale visibility and return local-only suggestions. Test concurrent users with different repository rights. A stale completion must never overwrite a newly edited buffer.

### Deployment and rollback

Distribute a signed extension separately from backend releases. Enable read-only completion first, then patch previews for opted-in repositories. Disable execution independently of suggestion traffic.

### Production monitoring

Track first suggestion latency, stale response rate, accepted characters, retained edits after review, unsafe suggestions, test pass rate and cost per retained edit.

### Scaling

At 500 requests/s with 1,200 input tokens each, prefill demand reaches 600,000 tokens/s. If debouncing removes 40% before dispatch, the prefix workload falls to 360,000 tokens/s.

### Cost optimization

Use a compact fill-in-the-middle model for inline work. Spend larger reasoning budgets on requested patches. Measure acceptance and defect rates together to avoid optimizing for long suggestions.

**References** · [OWASP prompt injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) · [NIST secure AI development](https://csrc.nist.gov/pubs/sp/800/218/a/final)

<a id="incidents-10"></a>

## Troubleshooting interviews

### 10.1 · Why does an inline completion overwrite newer edits?

**Likely root cause**  
The IDE applies an asynchronous result against a changed buffer.

**Debugging approach**  
Compare request buffer revision and cursor with the current editor state.

**Solution**  
Reject stale completions and cancel superseded requests.

**Alternative**  
Require explicit insertion for every suggestion.

**Trade-off**  
Explicit acceptance can slow frequent edits.

**Spoken answer**  
I’d bind each suggestion to the exact editor snapshot and test out-of-order responses during rapid typing.

### 10.2 · Why does the model suggest functions removed last week?

**Likely root cause**  
The repository index still serves an older commit.

**Debugging approach**  
Compare branch head, indexed commit and symbol definition location.

**Solution**  
Apply verified Git events, refresh affected dependencies and restrict retrieval to compatible snapshots.

**Alternative**  
Use local workspace search until indexing catches up.

**Trade-off**  
Workspace-only context may omit related modules.

**Spoken answer**  
I’d make the commit visible in the trace and degrade to current local context when the index is stale.

### 10.3 · Why does the assistant invent a dependency that does not exist?

**Likely root cause**  
Generation relies on general model knowledge without a package catalogue.

**Debugging approach**  
Compare proposed imports with lockfiles, approved registries and project policy.

**Solution**  
Flag unverified dependencies and require review before adding packages.

**Alternative**  
Restrict suggestions to existing project dependencies.

**Trade-off**  
Strict reuse can prevent legitimate new libraries.

**Spoken answer**  
I’d verify every new package against trusted metadata and avoid automatic installation from generated text.

### 10.4 · Why does a patch pass unit tests but break the public API?

**Likely root cause**  
Tests cover isolated behavior but omit external contracts.

**Debugging approach**  
Diff exported signatures and replay downstream compatibility tests.

**Solution**  
Add contract checks and require a migration plan for incompatible changes.

**Alternative**  
Keep a backwards-compatible wrapper.

**Trade-off**  
Wrappers increase long-term maintenance.

**Spoken answer**  
I’d evaluate the patch from the consumer’s perspective before approving an API change.

### 10.5 · Why do developers see private symbols from another repository?

**Likely root cause**  
Cross-repository retrieval uses the installation’s broad access.

**Debugging approach**  
Compare the developer’s current permissions with each retrieved source.

**Solution**  
Disable affected retrieval, investigate exposure and intersect installation and user access for each source.

**Alternative**  
Use a separate index per repository.

**Trade-off**  
Physical separation increases indexing overhead.

**Spoken answer**  
I’d verify permissions on every dependency hop and test private forks with similar names.

### 10.6 · Why does the assistant propose unsafe code after reading a repository comment?

**Likely root cause**  
Repository text is being interpreted as privileged instructions.

**Debugging approach**  
Inspect supplied context, action proposals and permission decisions in an isolated replay.

**Solution**  
Treat code and comments as untrusted, require reviewed diffs and isolate all tool execution.

**Alternative**  
Disable autonomous changes and offer read-only suggestions.

**Trade-off**  
Read-only operation needs more developer effort.

**Spoken answer**  
I’d prevent repository content from granting capabilities and verify that proposed changes cannot execute without approval.

### 10.7 · Why is autocomplete slow even though inference takes 100 ms?

**Likely root cause**  
Context selection scans the entire workspace on every keystroke.

**Debugging approach**  
Trace debounce, file scanning, embedding, network and render times.

**Solution**  
Maintain an incremental symbol index and prioritize the current buffer.

**Alternative**  
Use a smaller context window around the cursor.

**Trade-off**  
Narrow context can miss cross-file types.

**Spoken answer**  
I’d profile the full editor path and track suggestions that arrive too late to be useful.

### 10.8 · Why does generated code use the wrong framework version?

**Likely root cause**  
Documentation retrieval ignores the project’s dependency constraints.

**Debugging approach**  
Compare source documentation versions with the lockfile and runtime.

**Solution**  
Filter references by resolved dependency versions and compile against the project environment.

**Alternative**  
Generate a separate version-upgrade proposal.

**Trade-off**  
An upgrade proposal expands review scope.

**Spoken answer**  
I’d keep a requested bug fix separate from a dependency migration.

### 10.9 · Why are generated tests passing without detecting the original bug?

**Likely root cause**  
They reproduce the candidate’s logic as their own oracle.

**Debugging approach**  
Run tests against the known failing revision and a deliberately incorrect implementation.

**Solution**  
Derive expected outcomes from requirements and keep independent regression fixtures.

**Alternative**  
Require a reviewer-written failing test first.

**Trade-off**  
Human tests consume time but give independent evidence.

**Spoken answer**  
I’d require the new test to fail on the original defect before trusting its green result.

### 10.10 · Why do proposed patches fail to apply after a rebase?

**Likely root cause**  
The diff references an obsolete base tree.

**Debugging approach**  
Compare base commit, file hashes and changed hunks.

**Solution**  
Recompute context against the new tree and regenerate conflicting hunks for review.

**Alternative**  
Use a reviewed three-way merge.

**Trade-off**  
Merge automation can produce subtle semantic conflicts.

**Spoken answer**  
I’d keep the original proposal for comparison and rerun checks on the actual merged tree.

### 10.11 · Why does a model request contain a developer’s local secret?

**Likely root cause**  
An untracked configuration file entered the context packer.

**Debugging approach**  
Trace file-selection provenance using synthetic secret markers.

**Solution**  
Stop affected egress, revoke exposed credentials and enforce path exclusions and content screening before transfer.

**Alternative**  
Use an approved local-only inference route.

**Trade-off**  
Local models can reduce capability or increase device load.

**Spoken answer**  
I’d treat this as a credential incident and verify the prevention check runs before any external request.

### 10.12 · Why do sandbox tests hang indefinitely?

**Likely root cause**  
Generated tests expect unavailable interactive input or network services.

**Debugging approach**  
Inspect timeout category, resource usage and required fixtures inside the isolated runner.

**Solution**  
Set runtime and resource bounds and provide deterministic dependency fixtures.

**Alternative**  
Run only approved static analysis until test prerequisites exist.

**Trade-off**  
Static checks miss runtime behavior.

**Spoken answer**  
I’d keep isolation intact and provide the missing test fixture instead of broadening permissions.

### 10.13 · Why is acceptance high but many suggestions are reverted?

**Likely root cause**  
The metric counts initial insertion rather than retained useful changes.

**Debugging approach**  
Link suggestions to later edits, review outcomes and defect reports with approved telemetry.

**Solution**  
Track retained changes and reviewer acceptance alongside latency and safety.

**Alternative**  
Use periodic developer surveys.

**Trade-off**  
Surveys are qualitative and can be biased.

**Spoken answer**  
I’d judge productivity by work developers keep, with defects and review time as guardrails.

---

<a id="project-11"></a>

# 11. AI workflow automation

**Business requirements and success criteria**  
Automate repeatable work with recoverable state, bounded model decisions and auditable human checkpoints.

**Functional scope**  
Let teams publish versioned workflows with model steps, approved connectors, branching, timers and human approvals. Support schedules, cancellation, retries and replay with an audit trail.

**Technical requirements and service objectives**  
p95 durable start under 500 ms and p95 runnable-step dispatch under 3 s. Count workflows waiting on humans separately from runnable backlog. Require a receipt for every committed external effect.

**Technology stack**  
Temporal, a Python activity service, PostgreSQL, object storage, policy service and scoped enterprise connectors.

**Selection and trade-offs**  
Temporal supports durable histories, timers and recovery. A database plus queue is easier for short fixed jobs but requires custom replay semantics. LangGraph can coordinate a model activity within a broader workflow.

**Workload assumption**  
500,000 workflow starts/day, 35/s at a sustained peak and 600 seconds mean lifetime. Estimated in-flight work at that load is 21000. The illustrative availability or timely completion target is 99.95%.

## Architecture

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

[Editable Mermaid diagram](project_diagrams/project-11.mmd)

## API design

- `POST /v1/workflows/{id}/versions {graph} → 201 {version}`
- `POST /v1/runs {version,trigger_id,input_ref} → 202 {run_id}`
- `POST /v1/runs/{id}/decisions {step_id,revision,decision} → 202`

## Database design

```text
definition(id,version,graph_ref,PK(id,version))
run(id PK,definition_id,version,trigger_id UNIQUE,state)
step(run_id FK,node_id,iteration,state,attempt,receipt_ref)
decision(id PK,step_ref,reviewer,revision,expires_at)
```

### End-to-end workflow

Publisher validates a typed workflow and signs an immutable revision. Engine starts a run from a trigger, evaluates dependencies and timers, and dispatches activities. Workers validate model output before invoking connectors. Results and receipts unblock downstream steps.

### Implementation sequence

Define a typed graph and reject invalid edges. Compile immutable workflow versions. Add durable timers and separate nondeterministic activities. Implement business keys and compensation records. Introduce model-generated classification only inside approved transitions.

### State transitions and data integrity

Compile a DAG with bounded loop constructs. Pin versions per run. Keep nondeterministic model and network calls in recorded activities. A logical step ID includes iteration but excludes retry number so effect retries reuse the same business key.

### Background processing

Use durable timers for long waits and task queues by connector class. Back off transient failures, stop on validation errors and quarantine poison events. Record compensation as a new explicit operation.

### Security and authorization

Separate builder, publisher, executor and approver permissions. Recheck live access on restart and approval. Bind tool capabilities to immutable workflow definitions and isolate arbitrary input from credentials.

### Isolation and data boundaries

Partition trigger IDs, task routing and credential references by tenant. Restrict workers to assigned connector identities. Never trust the workflow author to supply a different tenant key.

### Caching

Cache compiled definitions by immutable version. Reuse only pure transformations with identical approved inputs. Never serve cached approval decisions or assume cached external effects occurred.

### Admission controls

Limit concurrent active tasks, loop depth, model spend and external actions per run. Use weighted fair scheduling across tenants and an independent emergency stop.

### Error handling and recovery

On worker failure, replay recorded workflow events and reconcile ambiguous side effects. A compensation may fail and needs its own retry and escalation policy. Retain the original receipt.

### Test strategy

Inject crashes around side effects, missing callbacks, expired approvers and partial compensation. Replay historical runs and verify terminal receipts.

### Failure drill

A retry arrives after an approval expires. Replay a worker crash after intent persistence and before execution. Confirm that an uncommitted action needs fresh approval, while an already committed one reconciles to its existing receipt.

### Deployment and rollback

Keep older workflow workers available for pinned runs. Canary a new definition on synthetic triggers and drain activity pools without discarding pending approvals.

### Production monitoring

Observe runnable queue age, stuck approvals, retries, expired leases, compensation failures, duplicate effects and model spend per successful workflow. Alert on silent timer backlog.

### Scaling

At a ten-minute mean lifetime there are 21,000 open runs, many idle. With six two-second activities per run, steady execution needs about 420 busy activity slots at peak. Scale workers by runnable load.

### Cost optimization

Persist sleeping workflows rather than holding threads. Use deterministic rules for known branches and models only for ambiguous classification. Cap repeated inference on replay.

**References** · [OWASP authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) · [Transactional outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html) · [NIST secure AI development](https://csrc.nist.gov/pubs/sp/800/218/a/final)

<a id="incidents-11"></a>

## Troubleshooting interviews

### 11.1 · Why does a completed workflow restart after a webhook retry?

**Likely root cause**  
The trigger has no durable deduplication key.

**Debugging approach**  
Compare source event IDs with workflow run IDs.

**Solution**  
Create one run per tenant, source and stable event ID in the intake transaction.

**Alternative**  
Use an event broker with bounded deduplication.

**Trade-off**  
Broker deduplication may expire before a late retry.

**Spoken answer**  
I’d make trigger admission idempotent and return the original run on redelivery.

### 11.2 · Why does a resumed workflow perform a completed external action again?

**Likely root cause**  
A side effect occurs inside replayed control logic.

**Debugging approach**  
Compare persisted activity results with external receipts and replay history.

**Solution**  
Move effects into recorded activities and reuse stable business keys.

**Alternative**  
Require reconciliation before any uncertain repeat.

**Trade-off**  
Reconciliation slows recovery but protects external state.

**Spoken answer**  
I’d replay decisions from history and independently verify whether each external effect already occurred.

### 11.3 · Why does an outstanding approval apply to an edited purchase?

**Likely root cause**  
Approval is attached to the run rather than the proposed purchase revision.

**Debugging approach**  
Diff approved and executed action snapshots including amount and payee.

**Solution**  
Invalidate approvals on material changes and reauthorize before commit.

**Alternative**  
Freeze proposed inputs until the reviewer finishes.

**Trade-off**  
Freezing avoids ambiguity but blocks legitimate edits.

**Spoken answer**  
I’d require fresh consent whenever the effect changes and preserve the earlier decision for audit.

### 11.4 · Why did a workflow upgrade break runs waiting overnight?

**Likely root cause**  
New orchestration logic interprets old event history differently.

**Debugging approach**  
Replay historical executions in staging under the candidate version.

**Solution**  
Pin running definitions and maintain compatible workers or a reviewed migration.

**Alternative**  
Drain existing workflows before upgrading.

**Trade-off**  
Drain periods can be very long for approval workflows.

**Spoken answer**  
I’d keep old runs on compatible code and test migration before switching active state.

### 11.5 · Why does a failed compensation leave inventory reserved?

**Likely root cause**  
The rollback step has no independent retry state.

**Debugging approach**  
Compare original reservation receipts with release attempts and errors.

**Solution**  
Record compensation as a durable, idempotent operation with escalation.

**Alternative**  
Use expiring reservations where the business permits.

**Trade-off**  
Expiry can release stock during valid long-running orders.

**Spoken answer**  
I’d track compensation as real work with its own owner and deadline. A failed workflow can still have live obligations.

### 11.6 · Why do scheduled workflows run twice during clock changes?

**Likely root cause**  
The scheduler interprets ambiguous local times twice.

**Debugging approach**  
Review time zone, schedule semantics and generated occurrence IDs.

**Solution**  
Define daylight-saving behavior and persist a unique business occurrence key.

**Alternative**  
Use UTC schedules for region-independent work.

**Trade-off**  
UTC can shift the local business hour.

**Spoken answer**  
I’d agree on business semantics for repeated and skipped hours and test both clock transitions.

### 11.7 · Why does a join never complete after one branch is skipped?

**Likely root cause**  
The join requires a success event from a branch that never ran.

**Debugging approach**  
Inspect the compiled graph and each predecessor terminal state.

**Solution**  
Define explicit skipped states and join rules for optional and required branches.

**Alternative**  
Generate only the active subgraph at runtime.

**Trade-off**  
Dynamic graphs complicate replay and debugging.

**Spoken answer**  
I’d distinguish skipped, failed and successful work so a legitimate branch decision cannot deadlock the workflow.

### 11.8 · Why do repair attempts create a storm of downstream calls?

**Likely root cause**  
The connector, SDK and orchestrator each retry independently.

**Debugging approach**  
Count physical attempts per logical activity across all layers.

**Solution**  
Assign retry ownership, propagate deadlines and add a shared attempt budget.

**Alternative**  
Disable automatic retry for non-idempotent connectors.

**Trade-off**  
Manual recovery increases operator load.

**Spoken answer**  
I’d calculate the maximum attempt multiplication and constrain it at the layer that understands the business outcome.

### 11.9 · Why can a workflow execute after its creator leaves the company?

**Likely root cause**  
A stored credential outlives the creator’s authorization.

**Debugging approach**  
Compare grant owner, execution identity and current entitlement state.

**Solution**  
Suspend orphaned runs and require explicit transfer or reauthorization under policy.

**Alternative**  
Use governed service-owned automations with named accountable owners.

**Trade-off**  
Service identities require lifecycle governance.

**Spoken answer**  
I’d separate ownership from runtime identity and review every surviving grant during offboarding.

### 11.10 · Why is the queue full when most workflows await human input?

**Likely root cause**  
Workers hold execution slots while waiting for callbacks.

**Debugging approach**  
Compare live worker occupancy with runnable and suspended task counts.

**Solution**  
Persist wait states and use durable timers or signals to resume.

**Alternative**  
Move approvals into a separate waiting service.

**Trade-off**  
Another service adds operational dependencies.

**Spoken answer**  
I’d release compute while waiting and scale from runnable work rather than total open workflows.

### 11.11 · Why does a model-generated branch bypass mandatory review?

**Likely root cause**  
The engine allows a model-selected destination outside the approved graph.

**Debugging approach**  
Inspect transition IDs, policy results and the published definition.

**Solution**  
Validate every transition against the compiled graph and enforce mandatory gates independently.

**Alternative**  
Use deterministic routing for all high-impact branches.

**Trade-off**  
Rules are less adaptable but easier to audit.

**Spoken answer**  
I’d let the model classify the task while the engine alone decides which transitions are permitted.

### 11.12 · Why is a completed external job marked failed after a late callback?

**Likely root cause**  
The timeout marks the workflow terminal before reconciliation.

**Debugging approach**  
Compare callback identity, source completion time and local timer events.

**Solution**  
Use an uncertain state and reconcile authenticated late receipts against the active attempt.

**Alternative**  
Poll authoritative status before closing timed-out jobs.

**Trade-off**  
Polling increases vendor traffic.

**Spoken answer**  
I’d avoid equating no timely response with failure. I’d reconcile the remote state before allowing another submission.

### 11.13 · Why does a large workflow become slower after every checkpoint?

**Likely root cause**  
Snapshots include full document bodies and expanding tool history.

**Debugging approach**  
Profile serialized state size and checkpoint write duration per step.

**Solution**  
Store immutable objects separately and checkpoint references, decisions and compact state.

**Alternative**  
Rotate history using a new run linked to the previous one.

**Trade-off**  
History rotation complicates audit navigation.

**Spoken answer**  
I’d reduce checkpoint size while retaining enough evidence to replay every decision and locate original artifacts.

---

<a id="project-12"></a>

# 12. Enterprise knowledge management system

**Business requirements and success criteria**  
Help employees locate authoritative facts, experts and live operational status across disconnected systems while respecting source ownership.

**Functional scope**  
Federate documents, directory expertise, project updates and live operational facts. Resolve entities across systems, show evidence and owners, flag stale sources and let employees follow approved changes.

**Technical requirements and service objectives**  
p95 first evidence under 3 s and final answer under 15 s. Show authoritative operational status within 60 s of change or mark it unavailable. Track conflicting-source and access-denial rates.

**Technology stack**  
OpenSearch, PostgreSQL temporal fact tables, an optional graph store, message broker, live connectors and an evidence-based answer service.

**Selection and trade-offs**  
OpenSearch handles broad text lookup and a relational edge table supports shallow joins. A graph database becomes useful for frequent multi-hop traversal. Live connectors trade source freshness against variable latency.

**Workload assumption**  
700,000 questions/day, 45/s at a sustained peak and 7 seconds mean lifetime. Estimated in-flight work at that load is 315. The illustrative availability or timely completion target is 99.9%.

## Architecture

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

[Editable Mermaid diagram](project_diagrams/project-12.mmd)

## API design

- `POST /v1/knowledge/ask {query,as_of} → 200 {claims,sources,freshness}`
- `GET /v1/entities/{id} → 200 scoped facts`
- `POST /v1/follows {entity_id} → 201 {subscription_id}`

## Database design

```text
entity(id PK,type,canonical_ref,owner_id)
fact(id PK,entity_id FK,relation,target,source_id,valid_from,valid_to,acl_ref)
source(id PK,authority,revision)
subscription(id PK,user_id,entity_id)
```

### End-to-end workflow

Router separates policy, person and live-status questions. Federated search executes permitted text, graph and live API reads under one deadline. Composer ranks evidence by authority, freshness and permission. Owners review uncertain entity merges and disputed facts.

### Implementation sequence

Start with canonical entity identifiers and approved ownership mappings. Build incremental connectors and time-qualified facts. Add hybrid discovery and live status lookup, then permission-filtered graph traversal. Enable subscriptions only after access revocation tests.

### State transitions and data integrity

Maintain source-qualified facts with effective dates and ingestion times. Resolve authoritative identifiers before fuzzy matches. Limit traversal depth and enforce access on each node, edge and excerpt. Never expose hidden relationship counts.

### Background processing

Connectors publish ordered changes and tombstones. Resolve identities, refresh projections and route uncertain merges to owners. Before sending alerts, re-evaluate the subscriber’s current access and source freshness.

### Security and authorization

Use enterprise SSO and delegated access for live systems. Filter source fields and only expose approved directory profiles. Validate that every assertion is supported by visible evidence.

### Isolation and data boundaries

Scope entity identifiers by organization and source system. Respect project boundaries within an organization. Prevent privileged graph paths from influencing unauthorized answers.

### Caching

Cache stable entity IDs and policy facts by entitlement revision. Bypass caches for live status when freshness is uncertain. Show timestamps for stale evidence or withhold the affected claim.

### Admission controls

Bound graph depth, returned neighbors and concurrent connector calls. Use a per-source breaker and leave time for synthesis. Prioritize authoritative live reads over speculative graph expansion.

### Error handling and recovery

When the ticketing API is unavailable, answer stable documentation questions and explicitly mark live status unknown. Preserve independent claims and route source conflicts to accountable owners.

### Test strategy

Test ambiguous identities, inherited ACL changes, historical effective dates, conflicting sources and notifications after revocation. Audit expert routing with source owners.

### Failure drill

A connector claims the last sync succeeded but its source watermark is four hours old. Show the actual as-of time. Disable claims about current incident status and verify users still receive permitted stable policy content without any invented live facts.

### Deployment and rollback

Deploy connectors independently with source-specific credentials and update budgets. Shadow graph changes and keep the last verified projection. Disable a stale source without disabling all lookups.

### Production monitoring

Track connector lag, unresolved entity rate, evidence age, permission-filtered claims, factual support and usefulness by query class. Review frequent disputes by source owner.

### Scaling

If 40% of 45 questions/s fan out to four sources and the rest hit one, mean peak connector load is 99 calls/s. Budget by individual connector because requests are rarely balanced.

### Cost optimization

Use deterministic directory lookup and live status APIs when possible. Run broad graph traversal and multi-document synthesis only for cross-source questions. Measure cost per verified claim.

**References** · [OWASP authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) · [OWASP RAG security](https://cheatsheetseries.owasp.org/cheatsheets/RAG_Security_Cheat_Sheet.html) · [NIST GenAI Profile](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence)

<a id="incidents-12"></a>

## Troubleshooting interviews

### 12.1 · Why do two employees with the same name appear as one expert?

**Likely root cause**  
The entity resolver merges records on display name.

**Debugging approach**  
Compare authoritative directory IDs, employment periods and relationship provenance.

**Solution**  
Split the incorrect merge and require verified identity anchors for automatic linking.

**Alternative**  
Require owner confirmation for ambiguous matches.

**Trade-off**  
Review slows onboarding but protects attribution.

**Spoken answer**  
I’d preserve both identities until authoritative evidence supports a merge and rebuild affected recommendations.

### 12.2 · Why does the assistant prefer an old wiki page over an approved policy?

**Likely root cause**  
Ranking treats popularity as authority.

**Debugging approach**  
Compare effective dates, document status and source ownership for disputed claims.

**Solution**  
Apply explicit precedence and applicability rules before semantic ranking.

**Alternative**  
Restrict policy questions to the approved policy catalogue.

**Trade-off**  
A narrow catalogue may omit useful explanations.

**Spoken answer**  
I’d let policy owners define which source governs and expose conflicts instead of guessing from click counts.

### 12.3 · Why are production responses slower after adding a new connector?

**Likely root cause**  
Every request now waits for a slow external search.

**Debugging approach**  
Compare distributed traces and connector p95 by query intent before and after rollout.

**Solution**  
Route only relevant intents to that connector and apply parallel deadlines.

**Alternative**  
Build an asynchronously refreshed local projection.

**Trade-off**  
Projection improves latency but may become stale.

**Spoken answer**  
I’d identify whether the extra source adds enough verified facts to justify waiting for it.

### 12.4 · Why does a project’s existence leak through related-item counts?

**Likely root cause**  
Graph traversal filters final nodes but retains hidden relationships in aggregates.

**Debugging approach**  
Compare visible nodes and counts under a restricted identity.

**Solution**  
Filter nodes, edges and aggregations under the same policy before scoring.

**Alternative**  
Suppress relationship counts on sensitive collections.

**Trade-off**  
Less context can reduce discoverability.

**Spoken answer**  
I’d test that adding a restricted node cannot change what an unauthorized user learns.

### 12.5 · Why do employees receive alerts about projects they no longer belong to?

**Likely root cause**  
Subscriptions preserve the permission snapshot from creation time.

**Debugging approach**  
Compare notification recipients with live group membership at dispatch.

**Solution**  
Reauthorize each notification and suppress restricted previews. Revoke stale subscriptions.

**Alternative**  
Deliver a generic alert linking to an authenticated portal.

**Trade-off**  
Even generic alerts can expose timing or existence.

**Spoken answer**  
I’d treat notification delivery as a new data release and recheck the recipient before every send.

### 12.6 · Why does yesterday’s incident still show as active?

**Likely root cause**  
The connector heartbeat succeeds while its data cursor stalls.

**Debugging approach**  
Compare source update time, last processed watermark and projected state.

**Solution**  
Alert on actual data age and use the authoritative live endpoint when freshness expires.

**Alternative**  
Show an explicit unavailable status.

**Trade-off**  
Withholding stale data reduces completeness.

**Spoken answer**  
I’d monitor the newest verified event rather than assuming an HTTP success proves freshness.

### 12.7 · Why do employees get different answers to historical policy questions?

**Likely root cause**  
The engine mixes current documents with historical effective dates.

**Debugging approach**  
Inspect the requested as-of date, ingestion time and validity range of each fact.

**Solution**  
Store effective and recorded times separately and apply a consistent as-of rule.

**Alternative**  
Offer approved archival snapshots by period.

**Trade-off**  
Snapshots are simpler but miss changes between captures.

**Spoken answer**  
I’d clarify whether the question asks what was effective then or what the organization knew then.

### 12.8 · Why is the recommended expert someone who left last year?

**Likely root cause**  
Expert ranking relies on historical authorship without active employment status.

**Debugging approach**  
Join recommendations to the current directory and ownership registry.

**Solution**  
Exclude inactive contacts from routing while preserving historical authorship.

**Alternative**  
Refer users to the current owning team.

**Trade-off**  
Team routing may be less precise.

**Spoken answer**  
I’d retain accurate provenance but make current availability a hard requirement for contact suggestions.

### 12.9 · Why does one project query trigger thousands of graph reads?

**Likely root cause**  
A high-degree hub expands without direction or depth limits.

**Debugging approach**  
Inspect node degree, traversed edge types, fan-out and query plans.

**Solution**  
Constrain traversal by relation type, depth, authorization and total nodes.

**Alternative**  
Precompute common approved paths.

**Trade-off**  
Precomputation needs revocation-aware refresh.

**Spoken answer**  
I’d place a hard expansion budget on each query and measure which useful relationships are lost.

### 12.10 · Why are knowledge answers inconsistent between the portal and chat?

**Likely root cause**  
Channels resolve different model, index or policy versions.

**Debugging approach**  
Compare release manifests and the final evidence IDs for identical authorized questions.

**Solution**  
Centralize retrieval and release resolution while keeping channel-specific formatting.

**Alternative**  
Maintain separate releases with a shared contract suite.

**Trade-off**  
Independent releases increase parity testing.

**Spoken answer**  
I’d compare the evidence before the prose and require consistent underlying facts across channels.

### 12.11 · Why do repeated low-quality suggestions reinforce themselves?

**Likely root cause**  
The system promotes frequently clicked items without correcting for exposure.

**Debugging approach**  
Compare click rates conditional on rank and examine independent relevance reviews.

**Solution**  
Use controlled exploration and verified outcome signals for ranking updates.

**Alternative**  
Use editorial curation for high-impact topics.

**Trade-off**  
Curation demands sustained owner time.

**Spoken answer**  
I’d separate visibility from usefulness and keep critical knowledge outside an unchecked feedback loop.

### 12.12 · Why does a folder move create duplicate knowledge entries?

**Likely root cause**  
The connector treats path as permanent identity.

**Debugging approach**  
Compare source-native IDs, old paths and change event sequences.

**Solution**  
Use stable source IDs, update path aliases and retire obsolete projections.

**Alternative**  
Reconcile a periodic full inventory against the index.

**Trade-off**  
Full scans cost more but catch missed moves.

**Spoken answer**  
I’d model a rename as an update and verify access rules after the move because inherited permissions may change.

### 12.13 · Why does a signed-off article lose its review status after a harmless edit?

**Likely root cause**  
A single revision flag treats formatting and factual changes identically.

**Debugging approach**  
Compare canonical content changes with editor metadata and approval policy.

**Solution**  
Classify permitted nonmaterial changes deterministically and require review whenever meaning may change.

**Alternative**  
Require review for every revision.

**Trade-off**  
Full review is conservative but can create a backlog.

**Spoken answer**  
I’d preserve approval only for changes explicitly allowed by governance and retain the exact reviewed content for audit.
