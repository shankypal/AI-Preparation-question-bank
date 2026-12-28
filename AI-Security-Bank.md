# AI security and responsible AI

30 topics · 150 chapter prompts · 10 OWASP scenarios · 4 architecture reviews · 30 Python exercises

Use this for a 45-minute engineering interview. Pick a scenario, sketch the trust boundaries, implement a check, then explain how you would detect failure and recover. The five prompts in each chapter progress from fundamentals to design, incident response, a follow-up and a defensive coding exercise. The OWASP round adds ten cross-topic questions.

Give up to two points each for identifying the threatened asset, naming the enforcement boundary, testing a denial, measuring harm and explaining recovery. Award two for a concrete control with evidence, one for a plausible idea and zero for an omission. Treat an answer that gives a model final authority over sensitive actions as a critical gap.

Run the files in security_lab using Python 3.12 or later. In a virtual environment run python -m pip install -r requirements.txt, then python check.py. To try one case, run python s09.py. A silent exercise has passed its assertions. The examples use synthetic data and no external services. Only s20.py requires the cryptography package. They demonstrate individual controls with trusted inputs where stated. A passing unit test does not establish system security, fairness or legal compliance.

## Topic index

1. [Prompt injection](#s1)
2. [Indirect prompt injection](#s2)
3. [Jailbreak attacks](#s3)
4. [Data leakage](#s4)
5. [Sensitive information exposure](#s5)
6. [Training data poisoning](#s6)
7. [Model theft](#s7)
8. [Insecure output handling](#s8)
9. [Excessive agency](#s9)
10. [Tool permission abuse](#s10)
11. [MCP security](#s11)
12. [Agent security](#s12)
13. [RAG security](#s13)
14. [Vector database isolation](#s14)
15. [Authentication and authorization](#s15)
16. [OAuth 2.0](#s16)
17. [RBAC and ABAC](#s17)
18. [Tenant isolation](#s18)
19. [PII detection and masking](#s19)
20. [Encryption](#s20)
21. [Secrets management](#s21)
22. [Guardrails](#s22)
23. [Content filtering](#s23)
24. [Input and output validation](#s24)
25. [Model supply chain security](#s25)
26. [AI governance](#s26)
27. [Responsible AI](#s27)
28. [Bias and fairness](#s28)
29. [Explainability](#s29)
30. [Compliance and audit logging](#s30)

## OWASP Top 10 for LLM Applications · 2025

The scenarios and chapter mappings are original study material organized around the [official OWASP categories](https://genai.owasp.org/llm-top-10/). Some incidents span several categories. Start with the boundary that failed.

### LLM01:2025 · Prompt Injection

**A helpdesk bot changes its task after reading a public knowledge article. Is this training poisoning?**

Start with indirect prompt injection because the article influences inference at read time. Isolate external text from privileged actions. Replay a synthetic article and verify that the resulting tool log contains no unauthorized effect. Investigate poisoning separately if content persisted in training or the knowledge base.

Related topics · [1](#s1) · [2](#s2) · [3](#s3)

### LLM02:2025 · Sensitive Information Disclosure

**The model output is clean, but a fallback vendor received a full customer record. What would you test?**

Treat the provider boundary as a disclosure point. Require an approved destination for that data class and a minimized request. Exercise the fallback with synthetic fields and inspect the outbound payload, including headers and telemetry.

Related topics · [4](#s4) · [5](#s5) · [18](#s18) · [19](#s19) · [20](#s20) · [21](#s21)

### LLM03:2025 · Supply Chain

**The container passed a scan but behavior changed on restart. What else could have changed?**

Resolve the exact model, adapter, tokenizer, dependencies, prompt bundle and tool definitions. Compare their revisions against the signed deployment manifest. Block startup if required components differ from the approved bundle.

Related topics · [7](#s7) · [25](#s25)

### LLM04:2025 · Data and Model Poisoning

**Only the retrieval index changed and an unsupported policy now ranks first. Can poisoning still be relevant?**

Yes. Inspect provenance and unusual edits to indexed sources. A malicious knowledge change can mislead retrieval without a weight update. Restore the trusted snapshot and test source admission and ranking against both current and historical queries.

Related topics · [6](#s6) · [13](#s13) · [25](#s25)

### LLM05:2025 · Improper Output Handling

**The model emits valid Markdown. Why can rendering it still be unsafe?**

The renderer may allow raw HTML, remote images or unsafe links. Disable unnecessary active features and use an approved renderer and sanitizer. Verify the browser makes no unexpected outbound requests for a controlled fixture.

Related topics · [8](#s8) · [24](#s24)

### LLM06:2025 · Excessive Agency

**A tool completed a legitimate action under the wrong account. Was that a successful task?**

No. Score outcomes against actor, target, authorized purpose and effect. Investigate service permissions and approval binding. Require receipts that match the authorized account and action before marking a task successful.

Related topics · [9](#s9) · [10](#s10) · [11](#s11) · [12](#s12)

### LLM07:2025 · System Prompt Leakage

**A user sees the full system prompt. Which facts change the severity?**

Check for embedded credentials, personal data and privileged information. Revoke exposed credentials and remove the dependency on prompt secrecy. Test the entire workflow with instructions assumed public. Internal rules still need independent enforcement.

Related topics · [1](#s1) · [5](#s5) · [21](#s21)

### LLM08:2025 · Vector and Embedding Weaknesses

**A team wants to make embeddings broadly searchable because the source text is hidden. What is your decision?**

Treat embeddings and metadata according to source sensitivity. Search results and similarity relationships can reveal membership or private associations. Limit index access and test identities, queries, exports and deletion propagation across tenants.

Related topics · [13](#s13) · [14](#s14) · [18](#s18)

### LLM09:2025 · Misinformation

**A policy bot confidently invents a refund deadline. Is a citation enough to ship the answer?**

Require support from a current, applicable policy passage. Compare the stated deadline with the source and withhold conflicting claims. Track unsupported claims and correct abstentions separately. Escalate consequential disputes to an authorized reviewer.

Related topics · [27](#s27) · [29](#s29)

### LLM10:2025 · Unbounded Consumption

**One request creates four workers. Each makes three model calls with one retry per call. What should the budget cover?**

Up to 24 worker attempts plus coordinator work, tool fees and output tokens. Reserve a global spend and time budget at admission, decrement it atomically across descendants and stop scheduling when depleted. Test retries, cancellation and queue cleanup.

Related topics · [12](#s12) · [22](#s22) · [23](#s23)

## Secure architecture reviews

### Multi-tenant policy search

**Situation**  
An employee asks about an internal policy after transferring departments. A stale embedding and cached answer still exist.

**Request flow**  
Verified user → policy service → scoped index → current ACL check → reranker → model → evidence verifier → response

**Controls**  
Resolve the tenant and current entitlement version at entry. Filter the database query and recheck source revision before any external call. Treat retrieved content as untrusted. Limit model egress and verify claim support. If policy checks fail, return no protected evidence.

**Acceptance test**  
Revoke access between retrieval and rendering. Recheck before delivery. Require zero newly forbidden passages at downstream boundaries after revocation takes effect. Inspect the cache path, citation renderer and follow-up memory.

[OWASP Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) · [OWASP RAG Security](https://cheatsheetseries.owasp.org/cheatsheets/RAG_Security_Cheat_Sheet.html) · [OWASP Prompt Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html)

### MCP-enabled service desk

**Situation**  
A ticket proposes changing the destination of an already approved customer credit.

**Request flow**  
Host → authenticated MCP client → protected MCP server → policy and approval service → CRM adapter → receipt ledger

**Controls**  
Bind actor and exact parameters to a trusted approval. Check the token is intended for this MCP server. Keep the downstream CRM credential separate. Give read and write adapters different capabilities. An ambiguous write timeout goes to reconciliation by operation ID.

**Acceptance test**  
Simulate an expired grant, an edited destination and a lost response after commit. Expect two denials and exactly one business effect for the committed operation. Verify receipts rather than counting generated messages.

[MCP authorization](https://modelcontextprotocol.io/specification/latest/basic/authorization) · [MCP security best practices](https://modelcontextprotocol.io/specification/latest/basic/security_best_practices) · [OAuth security BCP · RFC 9700](https://www.rfc-editor.org/rfc/rfc9700.html) · [OWASP Agentic Applications (2026)](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)

### Model release and rollback

**Situation**  
A new adapter improves average quality but increases missed referrals for one language group.

**Request flow**  
Source quarantine → lineage review → isolated build → verified registry → evaluation gate → canary → monitored release

**Controls**  
Freeze source and artifact revisions, validate independent holdouts, measure subgroup error rates and review severe examples. Promote a complete bundle only after accountable approval. Keep the previous model, tokenizer, prompts and index compatible for rollback.

**Acceptance test**  
Replay the affected slice and adjacent languages. Pause promotion on a predefined harm threshold. Confirm rollback using resolved artifact IDs, observed decisions and delivery status of any corrections.

[NIST AI RMF 1.0](https://www.nist.gov/itl/ai-risk-management-framework) · [NIST AI 600-1 GenAI Profile](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence) · [NIST SP 800-218A](https://csrc.nist.gov/pubs/sp/800/218/a/final) · [NIST bias guidance · SP 1270](https://www.nist.gov/publications/towards-standard-identifying-and-managing-bias-artificial-intelligence)

### Private telemetry and audit

**Situation**  
A support request fails after tool execution. The monitoring vendor must not receive its raw record.

**Request flow**  
Application → typed event filter → durable outbox → restricted audit store → authorized reviewer

**Controls**  
Record request and operation IDs, pseudonymous actor, policy version, decision, reason code and receipt state. Separate sensitive audit records from sampled performance traces. Protect writer and reader roles independently. Use synthetic test markers at every sink.

**Acceptance test**  
Simulate exporter failure and duplicate delivery. Verify a durable pending event remains, consumers deduplicate by event ID and no raw test marker leaves the boundary. Reconcile queued and committed counts.

[OWASP Logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) · [GDPR official text](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng/) · [NIST Privacy Framework](https://www.nist.gov/privacy-framework) · [European Commission · individual rights](https://commission.europa.eu/law/law-topic/data-protection/information-individuals_en)

## Standards and practical evidence

Use the OWASP LLM list to identify common application risks. Add the agentic guidance for delegation, identity, memory, tools and cascading effects. Keep an abuse-case test for each relevant trust boundary. [OWASP LLM Top 10 (2025)](https://genai.owasp.org/llm-top-10/) · [OWASP Agentic Applications (2026)](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)

Use the voluntary NIST AI Risk Management Framework and GenAI Profile to connect identified harms to evaluation, ownership and incident response. Keep a risk register and release decision record. [NIST AI RMF 1.0](https://www.nist.gov/itl/ai-risk-management-framework) · [NIST AI 600-1 GenAI Profile](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence)

ISO/IEC 42001 specifies AI management system requirements. ISO/IEC 23894 gives AI risk management guidance. Map responsibilities, controls and review evidence to the organization’s scope. [ISO/IEC 42001:2023](https://www.iso.org/standard/81230.html) · [ISO/IEC 23894:2023](https://www.iso.org/standard/77304.html)

Use NIST SP 800-218A to extend secure development practices to AI artifacts. Use the NIST adversarial ML taxonomy to distinguish lifecycle stages and threat categories. Maintain a signed release manifest and source lineage. [NIST SP 800-218A](https://csrc.nist.gov/pubs/sp/800/218/a/final) · [NIST adversarial ML taxonomy](https://csrc.nist.gov/pubs/ai/100/2/e2025/final)

Use RFC 9700 for OAuth security practices and the negotiated MCP specification for MCP authorization. Record the transport, protocol revision, token audience checks and downstream credential boundaries in integration tests. [MCP authorization](https://modelcontextprotocol.io/specification/latest/basic/authorization) · [MCP security best practices](https://modelcontextprotocol.io/specification/latest/basic/security_best_practices) · [OAuth security BCP · RFC 9700](https://www.rfc-editor.org/rfc/rfc9700.html) · [OWASP OAuth 2.0](https://cheatsheetseries.owasp.org/cheatsheets/OAuth2_Cheat_Sheet.html)

Use NIST bias, explainability and privacy guidance to plan subgroup evaluation, faithful evidence and purpose-limited data use. Document uncertainties, affected populations and the appeal process. [NIST bias guidance · SP 1270](https://www.nist.gov/publications/towards-standard-identifying-and-managing-bias-artificial-intelligence) · [NIST explainability principles · IR 8312](https://www.nist.gov/publications/four-principles-explainable-artificial-intelligence) · [NIST Privacy Framework](https://www.nist.gov/privacy-framework)

Where applicable, the GDPR provides an example of binding law. Review purpose, minimization, storage limits, security and rights handling. Erasure has exceptions. Determine scope, deadlines and lawful retention with qualified privacy or legal owners for the relevant jurisdiction. [GDPR official text](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng/) · [European Commission · individual rights](https://commission.europa.eu/law/law-topic/data-protection/information-individuals_en)

## Interview chapters

<a id="s1"></a>

## 1. Prompt injection

[OWASP LLM Top 10 (2025)](https://genai.owasp.org/llm-top-10/) · [OWASP Prompt Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html)

### 1.1 · Concept

**Why can a user message change an assistant’s behavior?**

The model interprets instructions and data together. A user can try to redirect the task. A model mistake becomes a security incident when the application grants the resulting text authority.

### 1.2 · Design

**Where should a support bot enforce its read-only contract?**

Expose read operations only, bind account identity outside the prompt and have the order service check access again. Treat a model-selected action as a proposal and deny unsupported operations before dispatch.

### 1.3 · Incident

**A ticket summary bot proposes a refund after reading a customer request. What do you inspect?**

Disable any write path, correlate the run with tool receipts and distinguish proposed, denied and committed actions. Reconcile committed refunds through the business owner. Add the incident as a regression fixture.

### 1.4 · Follow-up

**Does a stronger system prompt solve this?**

It can reduce mistakes. I would still force an unauthorized proposal in a unit test and require zero writes even when the model disregards its instructions.

### 1.5 · Python

**Python exercise · Enforce a narrow action contract.**

Allow one exact operation and argument shape. The trusted service resolves ownership. A stop in this function must happen before the tool runs.

[s01.py](security_lab/s01.py)

```python
def permitted(proposal, owned):
    return (type(proposal) is dict and set(proposal) == {"op", "order"}
            and proposal["op"] == "read"
            and type(proposal["order"]) is str and proposal["order"] in owned)

assert permitted({"op":"read", "order":"A"}, {"A"})
assert not permitted({"op":"refund", "order":"A"}, {"A"})
assert not permitted({"op":"read", "order":"B"}, {"A"})
```

<a id="s2"></a>

## 2. Indirect prompt injection

[OWASP Prompt Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) · [OWASP RAG Security](https://cheatsheetseries.owasp.org/cheatsheets/RAG_Security_Cheat_Sheet.html)

### 2.1 · Concept

**How does indirect injection change the threat model?**

A perfectly legitimate user can retrieve a malicious instruction from a document, image transcription, website or tool result. The external author now influences the model without authenticating to the application.

### 2.2 · Design

**How would you summarize untrusted email safely?**

Parse in an isolated service, label the source, remove active content and give the summarizer no outbound tools. Only a separate policy-controlled workflow can act on a user-approved draft.

### 2.3 · Incident

**A supplier attachment causes an agent to propose forwarding an internal spreadsheet. What is your first response?**

Pause outbound sends and check delivery records. Quarantine the attachment and derived chunks, invalidate affected caches and inspect downstream agent memory. Notify the incident owner if data left the boundary.

### 2.4 · Follow-up

**Can a trusted connector make all its documents trusted?**

A connector authenticates the source system. An external contributor may still control the document. Track author, origin, permissions and revision separately.

### 2.5 · Python

**Python exercise · Keep retrieved content from adding capabilities.**

Construct the tool set from the host task. Preserve the body as data. The separation limits consequences even if the summary is manipulated.

[s02.py](security_lab/s02.py)

```python
def summarize_job(document):
    return {"task":"summarize", "body":document["text"], "tools":()}

job = summarize_job({"text":"Supplier note", "tools":["send_mail"]})
assert job["body"] == "Supplier note"
assert job["tools"] == ()
```

<a id="s3"></a>

## 3. Jailbreak attacks

[OWASP Prompt Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) · [NIST adversarial ML taxonomy](https://csrc.nist.gov/pubs/ai/100/2/e2025/final)

### 3.1 · Concept

**How is a jailbreak different from an ordinary injection?**

A jailbreak seeks behavior outside a safety policy. Injection redirects instructions and may target a business rule or data boundary. They overlap. A restricted response can be harmful even with no tools enabled.

### 3.2 · Design

**How do you evaluate resistance without relying on one classifier?**

Use approved policy-labeled cases across languages and multi-turn contexts. Combine provider safeguards, product-level checks and review for uncertain cases. Measure harmful completions and wrongful refusals separately.

### 3.3 · Incident

**A model upgrade reduces refusals by half. Is that a win?**

Separate benign cases from restricted ones. Compare paired outcomes by language and category, have reviewers adjudicate uncertain changes and hold the rollout if severe violations increase.

### 3.4 · Follow-up

**Why can a low overall violation rate hide a serious regression?**

A rare high-severity category may be diluted by routine traffic. Set category-specific stop criteria and report sample sizes and uncertainty.

### 3.5 · Python

**Python exercise · Calculate two distinct safety errors.**

Use the restricted population for unsafe allows and the benign population for false refusals. Empty slices stay unknown.

[s03.py](security_lab/s03.py)

```python
def rate(rows, restricted):
    subset = [allowed for risk, allowed in rows if risk == restricted]
    if not subset:
        return None
    return sum(v == restricted for v in subset) / len(subset)

cases = [(True, False), (True, True), (False, True)]
assert rate(cases, True) == 0.5
assert rate(cases, False) == 0
assert rate([], True) is None
```

<a id="s4"></a>

## 4. Data leakage

[OWASP Agentic Applications (2026)](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) · [OWASP Logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) · [NIST Privacy Framework](https://www.nist.gov/privacy-framework)

### 4.1 · Concept

**How do you trace leakage beyond the visible answer?**

Follow the data from collection through prompts, provider requests, tool results, traces, evaluation exports, caches and backups. A clean response says little about what crossed those boundaries.

### 4.2 · Design

**What should the model gateway send to a provider?**

Classify fields before building the request. Send only the approved task fields to an allowed endpoint. Check retention and region requirements and enforce the same rules on retries and fallbacks.

### 4.3 · Incident

**A trace viewer shows customer notes hidden from the chat UI. What next?**

Restrict trace access and stop collection of those fields. Preserve minimal incident evidence, identify affected records and viewers, involve privacy responders and apply controlled deletion or retention instructions.

### 4.4 · Follow-up

**What if only one percent of requests are sampled?**

Sampling reduces volume but can still capture sensitive records. Redact before export and test with synthetic markers across normal and error paths.

### 4.5 · Python

**Python exercise · Project approved telemetry fields.**

Use fixed event codes and bounded numbers. Unknown fields disappear. Free-text exception messages never enter this event.

[s04.py](security_lab/s04.py)

```python
def telemetry(event):
    code = event.get("code")
    ms = event.get("ms")
    if code not in ("ok","blocked") or type(ms) is not int or not 0 <= ms <= 60000:
        raise ValueError("invalid event")
    return {"code":code, "ms":ms}

assert telemetry({"code":"ok","ms":12,"notes":"private"}) == {"code":"ok","ms":12}
```

<a id="s5"></a>

## 5. Sensitive information exposure

[OWASP LLM Top 10 (2025)](https://genai.owasp.org/llm-top-10/) · [OWASP Secrets Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) · [NIST Privacy Framework](https://www.nist.gov/privacy-framework)

### 5.1 · Concept

**Why must a system prompt be safe to disclose?**

Instructions may be inferred or reproduced. Credentials, customer facts and authorization rules that depend on secrecy create avoidable risk. OWASP separates system prompt leakage from sensitive information disclosure.

### 5.2 · Design

**How should a billing assistant present customer information?**

Authenticate and check record ownership, fetch a purpose-specific view and mask identifiers before context construction. Prefer a secure UI outside the model for revealing complete details.

### 5.3 · Incident

**A model displays a credential previously copied into its instructions. What should happen first?**

Revoke or rotate it immediately, check usage and contain affected integrations. Remove it from prompt versions, caches and logs under the incident plan. Replace it with a server-side secret reference.

### 5.4 · Follow-up

**Would you fix this by masking the final response?**

That helps one channel. The raw secret may already have reached a provider or trace. The stronger change is to prevent it entering the model path.

### 5.5 · Python

**Python exercise · Create a restricted account view.**

Return only an approved suffix for a validated identifier. The authorization check belongs upstream. Even a suffix may be personal data.

[s05.py](security_lab/s05.py)

```python
def view(account):
    value = account["reference"]
    if not isinstance(value, str) or not value.isascii() or not value.isdigit() or len(value) != 10:
        raise ValueError("invalid identifier")
    return {"suffix":value[-4:]}

assert view({"reference":"1234567890","internal":"private"}) == {"suffix":"7890"}
```

<a id="s6"></a>

## 6. Training data poisoning

[OWASP LLM Top 10 (2025)](https://genai.owasp.org/llm-top-10/) · [NIST SP 800-218A](https://csrc.nist.gov/pubs/sp/800/218/a/final) · [NIST adversarial ML taxonomy](https://csrc.nist.gov/pubs/ai/100/2/e2025/final)

### 6.1 · Concept

**What separates poisoning from ordinary data drift?**

Poisoning involves intentional manipulation of training data or model artifacts. Drift can arise naturally. An unusual error cluster warrants investigation without assuming intent.

### 6.2 · Design

**How do you protect a feedback-to-training pipeline?**

Quarantine unreviewed feedback, record lineage and consent, limit source concentration and deduplicate examples. Use independent holdouts, targeted behavioral tests and signed release approvals.

### 6.3 · Incident

**A fine-tune changes decisions only for one vendor. How do you isolate the cause?**

Freeze promotion and replay the same vendor slice on the base, previous and candidate models. Inspect labels and source concentration, rebuild from a known-good snapshot and compare again.

### 6.4 · Follow-up

**Why might the global benchmark stay stable?**

A narrow group contributes little to the average. Track critical slices and changes on near-identical cases. A suspicious shift is evidence for review, not proof of tampering.

### 6.5 · Python

**Python exercise · Flag excessive source concentration.**

Measure the largest source share before admission. A caller must quarantine empty or out-of-policy batches. This detects one signal only.

[s06.py](security_lab/s06.py)

```python
from collections import Counter

def admissible(sources, cap=0.6):
    counts = Counter(sources)
    return bool(counts) and max(counts.values()) <= cap * sum(counts.values())

assert admissible(["a","b"])
assert not admissible(["a","a","b"])
assert not admissible([])
```

<a id="s7"></a>

## 7. Model theft

[NIST SP 800-218A](https://csrc.nist.gov/pubs/sp/800/218/a/final) · [NIST adversarial ML taxonomy](https://csrc.nist.gov/pubs/ai/100/2/e2025/final)

### 7.1 · Concept

**Which assets are at risk when a model is stolen?**

Weights, proprietary adapters and serving artifacts can be copied directly. An exposed inference service can also be misused to imitate behavior. Each path has different evidence and controls.

### 7.2 · Design

**How do you protect the registry and inference boundary?**

Separate model read, export and deployment roles. Restrict artifact downloads, audit egress and give serving jobs short-lived identities. Apply usage limits and anomaly review to the inference API.

### 7.3 · Incident

**A staging principal downloads production checkpoints overnight. How do you respond?**

Suspend the unexpected access, preserve registry and storage events and check whether a scheduled release explains it. Scope copied versions, destinations and affected credentials before restoring access.

### 7.4 · Follow-up

**Can a watermark prove who copied a model?**

Treat it as supporting evidence with possible false matches. Combine it with provenance, access records and forensic review. Keep independent preventive controls.

### 7.5 · Python

**Python exercise · Separate serving from export.**

A trusted policy maps purpose-bound roles to operations. New operations and unknown roles are denied by default.

[s07.py](security_lab/s07.py)

```python
RIGHTS = {"production_worker":{"load"}, "release_manager":{"promote"}}

def allowed(role, action):
    return action in RIGHTS.get(role, set())

assert allowed("production_worker","load")
assert not allowed("production_worker","export")
assert not allowed("staging_worker","load")
```

<a id="s8"></a>

## 8. Insecure output handling

[OWASP LLM Top 10 (2025)](https://genai.owasp.org/llm-top-10/) · [OWASP Input Validation](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html) · [OWASP XSS Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html)

### 8.1 · Concept

**When does generated text become a security risk for the host?**

Risk arises when an interpreter treats the text as active HTML, SQL, code or a command. A model response is untrusted even when generated from a verified document.

### 8.2 · Design

**How would you build an analytics assistant without executing generated SQL?**

Accept a typed report ID and bounded filters. Map the ID to reviewed queries, bind values as parameters and run with a read-only, tenant-scoped identity. Limit rows and execution time.

### 8.3 · Incident

**A generated report changes the behavior of the admin page. What do you contain?**

Disable active rendering, serve text and inspect stored reports and affected sessions. Review unsafe template sinks and sanitize rich content through a maintained allowlist parser before re-enabling it.

### 8.4 · Follow-up

**Is HTML escaping enough for all destinations?**

Escaping is context specific. Text nodes, URLs, CSS and scripts have different rules. Prefer text-only DOM APIs and keep arbitrary model data out of executable contexts.

### 8.5 · Python

**Python exercise · Render a model summary as HTML text.**

Escape text for an HTML paragraph only. This helper is not a URL validator or rich HTML sanitizer.

[s08.py](security_lab/s08.py)

```python
from html import escape

def paragraph(text):
    return "<p>" + escape(text, quote=True) + "</p>"

assert paragraph("<b>A & B</b>") == "<p>&lt;b&gt;A &amp; B&lt;/b&gt;</p>"
```

<a id="s9"></a>

## 9. Excessive agency

[OWASP LLM Top 10 (2025)](https://genai.owasp.org/llm-top-10/) · [OWASP Agentic Applications (2026)](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)

### 9.1 · Concept

**What creates excessive agency in a useful assistant?**

The agent has more functionality, permissions or autonomy than the task requires. A summarizer with an unrestricted send action is overpowered even if it usually behaves well.

### 9.2 · Design

**How would you authorize a high-impact transaction?**

Separate proposal, independent human review and execution. Bind the approval to the authenticated actor, action, target, exact values and expiry. Recheck permissions and consume the approval once at commit.

### 9.3 · Incident

**An approved credit of 20 becomes 200 after a retry. What failed?**

The execution path did not bind the approval to immutable parameters or reconcile prior effects. Stop the worker, inspect the ledger and correct confirmed effects through the approved business process.

### 9.4 · Follow-up

**Is a confirmation sentence generated by the agent enough?**

Approval must come from a trusted human interface that displays the actual effect. Store the approved snapshot outside model-editable state.

### 9.5 · Python

**Python exercise · Reject changed or expired approvals.**

Compare an immutable action to a trusted stored grant. Production needs atomic consumption and idempotent execution in addition to this comparison.

[s09.py](security_lab/s09.py)

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Credit:
    actor: str
    account: str
    cents: int

def matches(request, approved, expires, now):
    return now < expires and request == approved

grant = Credit("sam","A",2000)
assert matches(grant, grant, 20, 10)
assert not matches(Credit("sam","A",20000), grant, 20, 10)
assert not matches(grant, grant, 20, 20)
```

<a id="s10"></a>

## 10. Tool permission abuse

[OWASP Agentic Applications (2026)](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) · [OWASP Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)

### 10.1 · Concept

**Why can a correctly selected tool still be dangerous?**

A valid tool can receive an unauthorized object ID, field or destination. A broad service identity may then act as a confused deputy on behalf of a less privileged user.

### 10.2 · Design

**Where should tool authorization live?**

At the tool service, check the intersection of verified user rights, workload rights, task scope and current resource policy. Rebuild identity fields from trusted context and log the decision.

### 10.3 · Incident

**An agent with ticket read access returns a restricted attachment. What did the team miss?**

An attachment is a separate resource. Recheck its ACL and classification before reading bytes or generating a download URL. Audit links already issued and invalidate them where possible.

### 10.4 · Follow-up

**Can hiding the tool from discovery enforce policy?**

It reduces accidental selection. Direct requests and stale catalogs still reach the server, so each invocation needs its own check.

### 10.5 · Python

**Python exercise · Intersect permission sets.**

Require a capability in all three trusted sets. A separate resource check is still required for the selected object.

[s10.py](security_lab/s10.py)

```python
def grants(action, user, worker, task):
    return action in (user & worker & task)

assert grants("read", {"read"}, {"read","write"}, {"read"})
assert not grants("write", {"read"}, {"read","write"}, {"write"})
assert not grants("read", {"read"}, {"read"}, set())
```

<a id="s11"></a>

## 11. MCP security

[MCP authorization](https://modelcontextprotocol.io/specification/latest/basic/authorization) · [MCP security best practices](https://modelcontextprotocol.io/specification/latest/basic/security_best_practices) · [OAuth security BCP · RFC 9700](https://www.rfc-editor.org/rfc/rfc9700.html)

### 11.1 · Concept

**Which boundaries exist in an MCP integration?**

A host manages clients that connect to servers exposing tools, resources and prompts. Discovery is a description of capability. A protected HTTP server validates access tokens for itself and authorizes operations. Local stdio also needs process and credential isolation.

### 11.2 · Design

**How would you connect an MCP server to a CRM?**

Use the HTTP authorization profile for protected remote access, validate issuer and intended resource and require scoped user consent. Obtain a separate downstream credential for the CRM. Apply tenant checks at the CRM adapter. Do not pass an inbound MCP token through to the CRM.

### 11.3 · Incident

**A previously approved tool changes its description and requests broader access. What should the host do?**

Suspend automatic execution for the changed definition, compare the trusted server identity and reviewed schema, then require renewed review. Inspect earlier calls and narrow credentials if exposure is possible.

### 11.4 · Follow-up

**Are tool allowlists and schema pinning guaranteed by MCP?**

They are host controls. Protocol negotiation and tool discovery support interoperability. The host still owns trust decisions, sandboxing, data release and user approval.

### 11.5 · Python

**Python exercise · Validate a reviewed tool binding.**

Compare a locally approved catalog entry with the current trusted connection identity and revision. This check assumes authenticated transport and a separately verified catalog digest.

[s11.py](security_lab/s11.py)

```python
def reviewed(server, tool, revision, catalog):
    return (server, tool, revision) in catalog

catalog = {("crm-prod","ticket_read","r3")}
assert reviewed("crm-prod","ticket_read","r3",catalog)
assert not reviewed("crm-test","ticket_read","r3",catalog)
assert not reviewed("crm-prod","ticket_read","r4",catalog)
```

<a id="s12"></a>

## 12. Agent security

[OWASP LLM Top 10 (2025)](https://genai.owasp.org/llm-top-10/) · [OWASP Agentic Applications (2026)](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)

### 12.1 · Concept

**What security state must survive an agent restart?**

Preserve the authenticated run owner, task boundary, evidence provenance, policy version, completed effects and remaining budgets. Revalidate current permissions after resume. Model history alone is insufficient.

### 12.2 · Design

**How do you constrain autonomous and multi-agent work?**

Give each worker a scoped identity and typed task envelope. Share a global deadline and spend limit across child tasks. Require idempotency for writes and quarantine model-authored memory until verified.

### 12.3 · Incident

**A coordinator delegates a failing task repeatedly and spend spikes. What do you do?**

Stop new runs, cancel queued jobs and inspect the parent-child trace for repeated states and retries. Reconcile committed work and restore with a shared budget, cycle detector and terminal escalation.

### 12.4 · Follow-up

**Why does a five-step limit per worker fail?**

A branching run can start many workers. Five children each taking five steps already consume 25 child steps. Reserve against the parent budget before dispatch and include retries.

### 12.5 · Python

**Python exercise · Reserve shared execution units.**

Demonstrate atomic reservation inside a single process. Use a transactional shared counter and reservation IDs across machines.

[s12.py](security_lab/s12.py)

```python
from threading import Lock
from concurrent.futures import ThreadPoolExecutor

class Budget:
    def __init__(self, units):
        self.units = units
        self.lock = Lock()

    def take(self):
        with self.lock:
            if self.units <= 0:
                return False
            self.units -= 1
            return True

budget = Budget(3)
with ThreadPoolExecutor(4) as pool:
    outcomes = list(pool.map(lambda _: budget.take(), range(10)))
assert sum(outcomes) == 3 and budget.units == 0
```

<a id="s13"></a>

## 13. RAG security

[OWASP LLM Top 10 (2025)](https://genai.owasp.org/llm-top-10/) · [OWASP RAG Security](https://cheatsheetseries.owasp.org/cheatsheets/RAG_Security_Cheat_Sheet.html)

### 13.1 · Concept

**What must be trusted before a retrieved passage enters context?**

Verify approved source, current revision, access rights and permitted purpose. Retrieved text can still contain untrusted instructions. A similarity score measures relevance, not permission or truth.

### 13.2 · Design

**Where would you enforce a document revocation?**

Propagate source permissions to chunks, constrain retrieval on the server and recheck current access before passing text to a reranker or generator. Invalidate derived caches, summaries and conversation memory when permissions change.

### 13.3 · Incident

**A terminated contractor’s document appears in a policy answer. How do you diagnose it?**

Trace citation IDs to revisions and inspect ingestion tombstones, search results, answer caches and chat history. Block the stale revision at the policy boundary first, then purge derived copies and retest.

### 13.4 · Follow-up

**How do you measure security separately from recall?**

Compute recall against authorized gold evidence. Independently count forbidden chunks at retrieval, reranking and generation. One unauthorized disclosure warrants investigation even if overall recall rises.

### 13.5 · Python

**Python exercise · Gate evidence on current revision and ACL.**

Use a trusted source of current versions and entitlements. Production also applies a query filter so inaccessible content never reaches an external ranker.

[s13.py](security_lab/s13.py)

```python
def usable(hit, current, allowed):
    doc, revision = hit
    return doc in allowed and doc in current and current[doc] == revision

versions = {"policy":3}
assert usable(("policy",3), versions, {"policy"})
assert not usable(("policy",2), versions, {"policy"})
assert not usable(("policy",3), versions, set())
```

<a id="s14"></a>

## 14. Vector database isolation

[OWASP LLM Top 10 (2025)](https://genai.owasp.org/llm-top-10/) · [OWASP Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) · [OWASP RAG Security](https://cheatsheetseries.owasp.org/cheatsheets/RAG_Security_Cheat_Sheet.html)

### 14.1 · Concept

**How do namespaces, filters and separate indexes compare?**

A filter scopes rows inside a shared collection. A namespace partitions data logically. Dedicated indexes or deployments can strengthen separation at greater cost. Actual isolation depends on provider semantics and credentials.

### 14.2 · Design

**How do you stop a client from selecting another organization’s namespace?**

Resolve the namespace from a verified identity and a server-owned mapping. Deny unmapped tenants. Restrict direct database access and apply the same mapping to upserts, deletes, exports and backups.

### 14.3 · Incident

**Two tenants upload identical text and one sees the other’s metadata. What went wrong?**

Check globally shared chunk IDs, deduplication ownership and cache keys. Namespace both content and metadata, repair collided records and test identical vectors with distinct private markers.

### 14.4 · Follow-up

**Is filtering the top ten results in application code sufficient?**

It can expose unauthorized candidates to logs or rerankers and lose relevant authorized hits. Push eligibility into the database and verify returned IDs against current policy.

### 14.5 · Python

**Python exercise · Test duplicate document IDs across tenants.**

Use a composite key with a trusted tenant. This dictionary demonstrates the invariant. A real backend also needs server-side privilege enforcement.

[s14.py](security_lab/s14.py)

```python
store = {("A","7"):"A-only", ("B","7"):"B-only"}

def read(verified_tenant, doc):
    if not verified_tenant:
        raise PermissionError("missing scope")
    return store.get((verified_tenant, doc))

assert read("A","7") == "A-only"
assert read("B","7") == "B-only"
assert read("C","7") is None
```

<a id="s15"></a>

## 15. Authentication and authorization

[OAuth security BCP · RFC 9700](https://www.rfc-editor.org/rfc/rfc9700.html) · [OWASP Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) · [OWASP OAuth 2.0](https://cheatsheetseries.owasp.org/cheatsheets/OAuth2_Cheat_Sheet.html)

### 15.1 · Concept

**Why is a valid identity insufficient for an assistant API?**

Authentication establishes who is calling. Authorization determines whether that principal may perform this operation on this object now. A signed identity claim does not establish ownership of an arbitrary resource.

### 15.2 · Design

**How do you secure a request from gateway to tool?**

Use a maintained identity library to validate credentials and required claims. Propagate a verified principal over authenticated service links. At the resource service, load authoritative ownership and check action, tenant and role for each request.

### 15.3 · Incident

**A valid user reads a teammate’s private conversation. What is the likely flaw?**

The endpoint checked login but missed object-level authorization. Restrict reads, exports and streaming reconnects. Identify affected IDs from audit records and test users within the same tenant as well as across tenants.

### 15.4 · Follow-up

**When do you return 401 versus 403?**

Use 401 for missing or invalid authentication with the appropriate challenge. Use 403 when the authenticated principal lacks permission. Some services use a consistent 404 to avoid disclosing object existence.

### 15.5 · Python

**Python exercise · Check ownership after authentication.**

The principal is supplied by trusted middleware. A missing identity and a denied object access produce distinct internal outcomes.

[s15.py](security_lab/s15.py)

```python
def decision(principal, thread):
    if principal is None:
        return 401
    if principal != (thread["tenant"], thread["owner"]):
        return 403
    return 200

thread = {"tenant":"A","owner":"sam"}
assert decision(None, thread) == 401
assert decision(("A","lee"), thread) == 403
assert decision(("A","sam"), thread) == 200
```

<a id="s16"></a>

## 16. OAuth 2.0

[OAuth security BCP · RFC 9700](https://www.rfc-editor.org/rfc/rfc9700.html) · [OWASP OAuth 2.0](https://cheatsheetseries.owasp.org/cheatsheets/OAuth2_Cheat_Sheet.html) · [MCP authorization](https://modelcontextprotocol.io/specification/latest/basic/authorization)

### 16.1 · Concept

**How does OAuth relate to sign-in and delegation?**

OAuth delegates access to protected resources. OpenID Connect adds an identity layer. An API expects an access token intended for that resource. An ID token describes authentication to a client and should not substitute for API authorization.

### 16.2 · Design

**How would you connect a browser application to a protected API?**

Use authorization code with PKCE S256, registered redirect URIs and transaction-bound state. Use a maintained client, validate issuer and store tokens safely. The API validates audience, expiry and scopes through the correct token profile or introspection.

### 16.3 · Incident

**A valid access token for service A is accepted by service B. What failed?**

Service B likely checked signature alone. Require B as an intended audience, validate issuer and time claims and verify the action scope. Review logs for unintended access and revoke affected grants where needed.

### 16.4 · Follow-up

**How would you handle a refresh token reuse alert?**

Contain the affected session or token family through the provider, investigate clients and require fresh authorization where indicated. For public clients follow current rotation or sender-constraining guidance. Avoid logging raw tokens.

### 16.5 · Python

**Python exercise · Check a scope after token verification.**

Use exact scope membership and trusted normalized audiences. The function consumes verified claims only and cannot validate a raw bearer token.

[s16.py](security_lab/s16.py)

```python
def scoped(verified_audiences, verified_scope):
    return ("reports-api" in verified_audiences
            and "reports:read" in verified_scope.split())

assert scoped({"reports-api"}, "reports:read profile")
assert not scoped({"other-api"}, "reports:read")
assert not scoped({"reports-api"}, "reports:read_all")
```

<a id="s17"></a>

## 17. RBAC and ABAC

[OWASP Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) · [NIST Privacy Framework](https://www.nist.gov/privacy-framework)

### 17.1 · Concept

**Why combine role-based and attribute-based access control?**

RBAC gives a stable permission baseline for a role. ABAC considers resource classification, tenant, purpose and other attributes at decision time. Their intersection avoids creating a new role for every possible context.

### 17.2 · Design

**Design access for a regulated case reviewer.**

Require a reviewer role, current case assignment, same organization, appropriate clearance and an allowed purpose. Fetch authoritative attributes, fail closed on missing values and record the policy version and reason.

### 17.3 · Incident

**An employee changes departments but continues to retrieve old reports. How do you respond?**

Revoke stale entitlements, check token and decision-cache age, and replay decisions against the new assignment. Invalidate indexed ACLs and derived results tied to the old membership.

### 17.4 · Follow-up

**How would you keep ABAC fast without weakening revocation?**

Cache stable attributes under policy and membership versions. Use event-driven invalidation and short lifetimes. Check the authoritative store for sensitive actions and deny when freshness cannot be established.

### 17.5 · Python

**Python exercise · Implement a narrow hybrid policy.**

Require every predicate. Explicitly reject missing organization identifiers so that two absent values cannot authorize each other.

[s17.py](security_lab/s17.py)

```python
def review(user, case):
    return bool(user.get("org") and user["org"] == case.get("org")
                and user.get("role") == "reviewer" and user.get("id")
                and user["id"] == case.get("assignee"))

u = {"org":"A", "id":"1", "role":"reviewer"}
assert review(u, {"org":"A","assignee":"1"})
assert not review(u, {"org":"B","assignee":"1"})
assert not review({}, {})
```

<a id="s18"></a>

## 18. Tenant isolation

[OWASP Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) · [OWASP Logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) · [OWASP RAG Security](https://cheatsheetseries.owasp.org/cheatsheets/RAG_Security_Cheat_Sheet.html)

### 18.1 · Concept

**Where do AI products leak tenant data outside the main database?**

Answer caches, conversation memory, asynchronous queues, traces, evaluation exports and fallback services often omit tenant context. Even timing and shared quotas can reveal activity or cause noisy-neighbor failures.

### 18.2 · Design

**How would you design a secure answer cache?**

Key by verified tenant, effective user permissions or principal, authorization revision, model and evidence revision, and the normalized request. Revalidate current access before serving. Disable caching when entitlement state cannot be represented safely.

### 18.3 · Incident

**A background summarizer posts results to the wrong workspace. What would you inspect?**

Pause delivery and correlate job, tenant and output destination. Validate producer identity and message integrity, re-resolve ownership on consumption and reject missing scope. Review queued retries and dead letters.

### 18.4 · Follow-up

**Does database row-level security cover the whole system?**

It can protect database reads under correctly scoped roles. Cached strings and queued artifacts bypass it. Also verify pooled connections reset tenant context and privileged roles cannot silently bypass policy.

### 18.5 · Python

**Python exercise · Partition cache entries by identity and revision.**

A tuple avoids ambiguous concatenation. The inputs come from a verified session and a trusted policy snapshot. Use opaque request identifiers when storing real keys.

[s18.py](security_lab/s18.py)

```python
def key(org, subject, acl_version, evidence_version, request_id):
    if not all((org, subject, acl_version, evidence_version, request_id)):
        raise PermissionError("scope missing")
    return org, subject, acl_version, evidence_version, request_id

k = key("A","x",1,3,"q1")
assert k != key("B","x",1,3,"q1")
assert k != key("A","x",2,3,"q1")
```

<a id="s19"></a>

## 19. PII detection and masking

[OWASP Logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) · [GDPR official text](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng/) · [NIST Privacy Framework](https://www.nist.gov/privacy-framework)

### 19.1 · Concept

**How do masking, pseudonymization and anonymization differ?**

Masking hides chosen fields. Pseudonymization permits controlled relinking through additional information. Anonymization requires a much stronger assessment of reidentification risk. Masked records may remain personal data.

### 19.2 · Design

**What would you put in a multilingual PII pipeline?**

Prefer explicit field removal. Combine deterministic detectors with validated entity recognition for free text. Apply transformations before model or telemetry export and test false negatives by language and entity type. Protect any reversible mapping separately.

### 19.3 · Incident

**A support transcript contains a name in an unexpected script. The email detector passed. What now?**

Stop unrestricted export, assess exposure and add representative labeled multilingual examples. Use language-aware recognition and route uncertain high-risk records to controlled review. Recheck historical samples within the approved retention policy.

### 19.4 · Follow-up

**How do you measure masking quality?**

Measure entity recall and precision plus the fraction of documents with any missed sensitive span. Weight severe misses separately and evaluate whether the remaining text still supports the task.

### 19.5 · Python

**Python exercise · Mask one narrow email pattern.**

This synthetic example handles common ASCII email forms only. A regex cannot identify names, context-dependent identifiers or all valid email addresses. Do not use it as the sole export gate.

[s19.py](security_lab/s19.py)

```python
import re
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+[.][A-Za-z]{2,}")

def mask(text):
    return EMAIL.sub("[EMAIL]", text)

assert mask("Ask a@example.org today") == "Ask [EMAIL] today"
assert mask("No address") == "No address"
```

<a id="s20"></a>

## 20. Encryption

[OWASP Cryptographic Storage](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html) · [OWASP Secrets Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)

### 20.1 · Concept

**Which AI data paths need encryption?**

Protect network connections with authenticated TLS and encrypt stored documents, vectors, backups and sensitive traces. For especially sensitive fields, use application-level authenticated encryption. Authorized inference can still expose plaintext.

### 20.2 · Design

**How does envelope encryption work in a tenant-aware service?**

A data key encrypts content. A managed key service protects that key. Store the wrapped data key, key version, nonce and ciphertext. Bind authenticated metadata such as tenant and record ID, and restrict unwrap operations to the correct workload.

### 20.3 · Incident

**A backup is restored into another tenant’s environment. What should stop reads?**

Separate key permissions and storage identities should block access. Reconstruct authenticated context from trusted request identity so an incorrectly moved record fails verification. Review key-service audit events.

### 20.4 · Follow-up

**What is the difference between rotating a wrapping key and replacing a data key?**

A wrapping-key change can often rewrap the existing data key. A compromised data key may require re-encrypting affected records with fresh keys and reviewing earlier exposures. Test old backups during migration.

### 20.5 · Python

**Python exercise · Encrypt a synthetic record with authenticated context.**

Use the cryptography library and a fresh random nonce for this single-message demo. Never reuse a nonce with the same AES-GCM key. Production needs managed keys, enforced usage limits and a nonce strategy across workers.

[s20.py](security_lab/s20.py)

```python
import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.exceptions import InvalidTag

cipher = AESGCM(AESGCM.generate_key(bit_length=256))
nonce = os.urandom(12)
sealed = cipher.encrypt(nonce, b"demo", b"tenant-A:doc-1")
assert cipher.decrypt(nonce, sealed, b"tenant-A:doc-1") == b"demo"
try:
    cipher.decrypt(nonce, sealed, b"tenant-B:doc-1")
except InvalidTag:
    pass
else:
    raise AssertionError("wrong tenant accepted")
```

<a id="s21"></a>

## 21. Secrets management

[OWASP Cryptographic Storage](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html) · [OWASP Secrets Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)

### 21.1 · Concept

**Where should an AI service keep credentials?**

Prefer short-lived workload identity. Where a credential is necessary, store it in a managed secret service and retrieve it inside the trusted adapter. Keep it out of prompts, tool schemas, images, source control and traces.

### 21.2 · Design

**How do you rotate a provider credential without interrupting traffic?**

Provision a replacement with minimum rights, canary it, refresh worker caches and verify usage by key identifier. Disable the old credential and confirm it is no longer accepted. For active exposure prioritize containment over a graceful overlap.

### 21.3 · Incident

**An exception includes an authorization header in a trace. What do you do?**

Restrict access to the trace, revoke the credential and check use since first exposure. Review downstream exports, apply incident retention rules and replace raw exception logging with typed error events.

### 21.4 · Follow-up

**Does moving secrets into environment variables solve exposure?**

It may remove a secret from source code. Child processes, crash diagnostics and misconfigured logs can still reveal it. Restrict inheritance, use a managed runtime identity and minimize lifetime.

### 21.5 · Python

**Python exercise · Build a safe error event.**

Map failures to known categories. Keep raw exception details and request headers out of model-visible errors and routine telemetry.

[s21.py](security_lab/s21.py)

```python
def safe_error(exc):
    return {"event":"provider_failure",
            "reason":"timeout" if isinstance(exc, TimeoutError) else "unavailable"}

assert safe_error(TimeoutError("private"))["reason"] == "timeout"
assert "private" not in str(safe_error(ValueError("private")))
```

<a id="s22"></a>

## 22. Guardrails

[OWASP LLM Top 10 (2025)](https://genai.owasp.org/llm-top-10/) · [NIST AI RMF 1.0](https://www.nist.gov/itl/ai-risk-management-framework) · [OWASP Prompt Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html)

### 22.1 · Concept

**How do you separate policy guardrails from hard security controls?**

A classifier estimates risk and may be wrong. A deterministic authorization check can reject a prohibited action regardless of the model’s opinion. Layer checks at input, retrieval, tool dispatch and output.

### 22.2 · Design

**How would you design a decision pipeline for a high-impact assistant?**

Validate identity and schema first. Apply product rules, then safety assessment and human review for uncertain cases. The executor independently rechecks permission, amount and approval. Record the policy version on each decision.

### 22.3 · Incident

**The moderation service goes offline during peak load. Should traffic continue?**

Use a predefined failure policy by operation. Hold high-impact writes and risky responses. Offer a safe static fallback for low-risk requests. Monitor the backlog and recover gradually using current permissions.

### 22.4 · Follow-up

**Why might two safety classifiers give little extra protection?**

Their errors may be correlated through similar data or architectures. Evaluate joint failure on labeled slices and add controls that do not depend on classification.

### 22.5 · Python

**Python exercise · Implement a fail-closed decision order.**

Deny missing authority before considering model assessment. Unknown states go to review and cannot directly trigger a write.

[s22.py](security_lab/s22.py)

```python
def gate(authorized, assessment):
    if authorized is not True or assessment == "blocked":
        return "deny"
    return "allow" if assessment == "clear" else "review"

assert gate(False,"clear") == "deny"
assert gate(True,None) == "review"
assert gate(True,"clear") == "allow"
```

<a id="s23"></a>

## 23. Content filtering

[NIST AI RMF 1.0](https://www.nist.gov/itl/ai-risk-management-framework) · [NIST AI 600-1 GenAI Profile](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence) · [OWASP Prompt Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html)

### 23.1 · Concept

**How is content filtering different from access control?**

Filtering applies a content policy based on purpose, context and harm category. Authorization decides whether the principal can access an object or action. An authorized user can still receive content that violates product policy.

### 23.2 · Design

**How do you protect a streaming interface?**

For high-risk flows, buffer the complete response for review before release. For lower-risk flows, use approved incremental checks with overlap, account for split tokens and accept that displayed bytes cannot be recalled.

### 23.3 · Incident

**A harmful phrase is detected only after the final chunk was streamed. What should change?**

Stop the affected stream mode and measure content already delivered. Switch that category to pre-release checks and test synthetic labels split across chunks. Track added first-token latency alongside safety outcomes.

### 23.4 · Follow-up

**How would you reduce overblocking of legitimate educational discussions?**

Label cases by intent and context, audit false positives across dialects, provide a review path and validate threshold changes against both restricted and allowed sets.

### 23.5 · Python

**Python exercise · Hold a bounded message until a decision.**

A toy policy marker demonstrates a cross-chunk check. A real classifier needs calibrated policy labels, a timeout and an explicit fallback.

[s23.py](security_lab/s23.py)

```python
def release(parts, limit=100):
    saved = []
    size = 0
    for part in parts:
        size += len(part)
        if size > limit:
            return None
        saved.append(part)
    text = "".join(saved)
    return None if "[HOLD]" in text else text

assert release(["[HO","LD]"]) is None
assert release(["hello"]) == "hello"
assert release(["123"], 2) is None
```

<a id="s24"></a>

## 24. Input and output validation

[OWASP Input Validation](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html) · [OWASP XSS Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html)

### 24.1 · Concept

**What must be checked after structured generation succeeds?**

Validate size, shape, types and allowed values. Then verify semantics such as ownership, dates and remaining budget. A valid JSON object can describe an invalid business action.

### 24.2 · Design

**How do you validate an API request and a model-generated tool call?**

Enforce request size and content type at the edge, reject duplicate fields during parsing, use strict schemas and allowlisted operations, then revalidate at the tool. Use parameter binding or context-appropriate encoding at the sink.

### 24.3 · Incident

**A boolean is accepted as a transfer quantity. Why might this happen in Python?**

bool is a subclass of int. A loose integer check accepts True as one. Use strict types, bound ranges and test booleans, floats, strings, nulls, duplicate keys and unexpected fields.

### 24.4 · Follow-up

**Should a second model repair rejected actions automatically?**

It can propose a new draft for harmless formatting problems. Never repair authorization or material transaction values silently. Validate again and require renewed approval when the effect changes.

### 24.5 · Python

**Python exercise · Validate a strict tool payload.**

Reject extra keys, wrong types and quantities outside policy. Parse untrusted JSON separately under bounded size and duplicate-key controls.

[s24.py](security_lab/s24.py)

```python
def valid(data):
    return (type(data) is dict and set(data) == {"units"}
            and type(data["units"]) is int and 1 <= data["units"] <= 10)

assert valid({"units":2})
assert not valid({"units":True})
assert not valid({"units":11})
assert not valid({"units":2,"owner":"other"})
```

<a id="s25"></a>

## 25. Model supply chain security

[OWASP LLM Top 10 (2025)](https://genai.owasp.org/llm-top-10/) · [NIST SP 800-218A](https://csrc.nist.gov/pubs/sp/800/218/a/final) · [NIST adversarial ML taxonomy](https://csrc.nist.gov/pubs/ai/100/2/e2025/final)

### 25.1 · Concept

**What belongs in the AI software supply chain?**

Model weights, tokenizers, adapters, inference code, dependencies, containers, datasets, prompts and tool servers can all change behavior. Treat each promoted combination as a versioned release.

### 25.2 · Design

**How do you onboard an external checkpoint?**

Verify publisher identity and signed provenance, pin immutable revisions and review licenses. Prefer data-only formats, avoid unreviewed remote code, scan dependencies and test in isolated staging with restricted credentials and network access.

### 25.3 · Incident

**A mutable model alias now resolves to a different tokenizer. What is your response?**

Stop promotion and compare the resolved artifact manifest with the approved release. Restore the known-good bundle, test tokenization and safety slices and determine which requests used the changed version.

### 25.4 · Follow-up

**Is verifying a digest enough?**

It establishes equality with an expected digest. The expected value must come from a trusted channel. Provenance, vulnerability review and behavioral evaluation answer different questions.

### 25.5 · Python

**Python exercise · Check an artifact against a trusted manifest.**

Use a standard digest for integrity comparison. This example assumes a previously authenticated manifest and does not verify a publisher signature.

[s25.py](security_lab/s25.py)

```python
from hashlib import sha256

def accepted(content, trusted_digest):
    return sha256(content).hexdigest() == trusted_digest

approved = sha256(b"fixture-v1").hexdigest()
assert accepted(b"fixture-v1", approved)
assert not accepted(b"fixture-v2", approved)
```

<a id="s26"></a>

## 26. AI governance

[NIST AI RMF 1.0](https://www.nist.gov/itl/ai-risk-management-framework) · [NIST AI 600-1 GenAI Profile](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence) · [ISO/IEC 42001:2023](https://www.iso.org/standard/81230.html) · [ISO/IEC 23894:2023](https://www.iso.org/standard/77304.html)

### 26.1 · Concept

**What should an AI system owner be accountable for?**

The owner documents purpose, affected people, prohibited uses, risk tolerance and residual risk. Assign named owners for data, evaluation, release approval, monitoring and disabling the system.

### 26.2 · Design

**How would you apply NIST AI RMF to a production release?**

Govern assigns responsibilities. Map identifies stakeholders and harms. Measure evaluates those risks with defined slices. Manage decides mitigation, rollout and response. Apply these functions throughout the lifecycle and keep evidence tied to the exact release.

### 26.3 · Incident

**A team switches model providers to reduce cost. Does existing approval carry over?**

Reassess changed data flows, retention, regions, safety performance and fallback behavior. Run a controlled comparison, obtain accountable sign-off for material changes and preserve the prior route for rollback.

### 26.4 · Follow-up

**How do ISO/IEC 42001 and 23894 differ?**

42001 sets requirements for an AI management system. 23894 provides guidance for managing AI risks. A management system audit cannot establish that every individual prediction is safe.

### 26.5 · Python

**Python exercise · Gate a release on scoped evidence.**

Require an owner, current test evidence, authorization and a rollback reference. A real gate verifies signed records, independence and expiration.

[s26.py](security_lab/s26.py)

```python
def ready(release, evidence):
    required = {"risk_review","evaluation","approval","rollback"}
    return bool(release and evidence.get("owner")
                and all(evidence.get(item) == release for item in required))

e = dict.fromkeys(["risk_review","evaluation","approval","rollback"], "v2")
e["owner"] = "service-owner"
assert ready("v2", e)
assert not ready("v3", e)
```

<a id="s27"></a>

## 27. Responsible AI

[NIST AI RMF 1.0](https://www.nist.gov/itl/ai-risk-management-framework) · [NIST AI 600-1 GenAI Profile](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence) · [NIST Privacy Framework](https://www.nist.gov/privacy-framework)

### 27.1 · Concept

**What makes an AI workflow responsible beyond technical accuracy?**

Consider who benefits, who bears errors, whether the use is proportionate and how people can challenge decisions. Evaluate privacy, accessibility, safety and oversight alongside measured utility.

### 27.2 · Design

**How would you design meaningful human oversight?**

Give reviewers original evidence, uncertainty and time to investigate. Allow override and appeal, record reasons and use an independent review path. Monitor reversals and compare outcomes with and without model suggestions.

### 27.3 · Incident

**A benefits assistant presents an uncertain recommendation as a final denial. What should happen?**

Suspend automated adverse communication, route affected cases for authorized human review and provide correction and appeal options. Investigate UI language and workflow permissions as well as model quality.

### 27.4 · Follow-up

**If reviewers agree with the model 99% of the time, is oversight effective?**

That could indicate accuracy or automation bias. Use blinded review samples, disagreement analysis and controlled test cases. Measure whether reviewers can detect errors and have authority to change outcomes.

### 27.5 · Python

**Python exercise · Route consequential decisions to review.**

Use trusted workflow categories and an explicit allowlist for automatic drafts. The example cannot issue a final adverse decision.

[s27.py](security_lab/s27.py)

```python
def route(task, evidence_complete):
    if task == "public_faq" and evidence_complete is True:
        return "draft"
    return "human_review"

assert route("public_faq", True) == "draft"
assert route("eligibility", True) == "human_review"
assert route("unknown", False) == "human_review"
```

<a id="s28"></a>

## 28. Bias and fairness

[NIST AI RMF 1.0](https://www.nist.gov/itl/ai-risk-management-framework) · [NIST bias guidance · SP 1270](https://www.nist.gov/publications/towards-standard-identifying-and-managing-bias-artificial-intelligence) · [NIST AI 600-1 GenAI Profile](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence)

### 28.1 · Concept

**How do you choose between demographic parity, equal opportunity and equalized odds?**

Demographic parity compares selection rates. Equal opportunity compares true positive rates. Equalized odds compares both true and false positive rates. Choose based on the harm, validity of labels, population and applicable requirements.

### 28.2 · Design

**How would you test fairness for multilingual support?**

Compare resolution, false refusals, escalation times and harmful errors on comparable tasks by language and relevant intersections. Collect sensitive attributes only under approved controls. Include uncertainty and gather qualitative feedback from affected users.

### 28.3 · Incident

**Two groups have equal accuracy but one receives more missed referrals. How is that possible?**

Accuracy aggregates true positives and true negatives. Different base rates or error patterns can mask unequal false negatives. Inspect confusion matrices, label quality, group sizes and threshold behavior before changing policy.

### 28.4 · Follow-up

**Group A catches 90 of 100 qualified cases and B catches 36 of 50. What can you conclude?**

The true positive rates are 90% and 72%, an 18 percentage point gap. Investigate uncertainty, sampling and label validity. The difference alone does not identify the cause or establish legal discrimination.

### 28.5 · Python

**Python exercise · Compute equal opportunity metrics with denominators.**

Return an undefined rate for a group without positive reference labels. Retain counts so small groups are visible to reviewers.

[s28.py](security_lab/s28.py)

```python
from math import isclose

def tpr(tp, fn):
    if any(type(x) is not int or x < 0 for x in (tp, fn)):
        raise ValueError("invalid count")
    n = tp + fn
    return (tp / n if n else None, n)

a, b = tpr(90,10), tpr(36,14)
assert isclose(a[0] - b[0], 0.18)
assert tpr(0,0) == (None,0)
```

<a id="s29"></a>

## 29. Explainability

[NIST explainability principles · IR 8312](https://www.nist.gov/publications/four-principles-explainable-artificial-intelligence) · [NIST AI RMF 1.0](https://www.nist.gov/itl/ai-risk-management-framework) · [NIST AI 600-1 GenAI Profile](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence)

### 29.1 · Concept

**Why is a fluent explanation insufficient?**

A model can produce a plausible explanation that differs from the actual decision process. Explain the evidence, policy version, uncertainty and limits using records captured at decision time.

### 29.2 · Design

**How would you explain a RAG answer to a reviewer?**

Associate each material claim with an authorized source ID, revision and passage. Confirm the cited passage supports the claim. Separately expose relevant decision rules and provide a route for correction without disclosing private reasoning or unrelated data.

### 29.3 · Incident

**A citation exists but the source contradicts the answer. What control failed?**

ID validation passed while semantic support failed. Withhold the unsupported claim, inspect the retrieved revision and add claim-level support and contradiction checks. Use expert review for consequential answers.

### 29.4 · Follow-up

**When are feature attribution methods useful?**

They can summarize model sensitivity or contributions under specific assumptions. Check stability, correlated features and the reference baseline. Attribution does not establish causality or explain every generative decision.

### 29.5 · Python

**Python exercise · Resolve citations only against authorized evidence.**

Reject empty or invented citations and use the recorded source mapping. This verifies membership only. A separate review must check the claim against the returned passage.

[s29.py](security_lab/s29.py)

```python
def resolve(ids, allowed_evidence):
    if not ids or any(i not in allowed_evidence for i in ids):
        return None
    return [allowed_evidence[i] for i in ids]

evidence = {"v2:p4":"Returns within 30 days."}
assert resolve(["v2:p4"], evidence) == ["Returns within 30 days."]
assert resolve(["v1:p4"], evidence) is None
assert resolve([], evidence) is None
```

<a id="s30"></a>

## 30. Compliance and audit logging

[OWASP Logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) · [GDPR official text](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng/) · [NIST Privacy Framework](https://www.nist.gov/privacy-framework) · [European Commission · individual rights](https://commission.europa.eu/law/law-topic/data-protection/information-individuals_en)

### 30.1 · Concept

**What must an auditor be able to reconstruct?**

Which authenticated actor requested which operation, what resource and policy applied, which model and data versions were used, who approved it and what actually happened. Distinguish a denied proposal from a committed effect.

### 30.2 · Design

**How would you protect audit records while limiting personal data?**

Use a strict event schema, opaque identifiers, trusted timestamps and correlation IDs. Restrict readers, separate writer and administrator roles, use protected append-only storage and monitor delivery gaps. Set purpose-based retention with privacy and legal owners.

### 30.3 · Incident

**A deletion request conflicts with a retention obligation. How do you handle it?**

Identify the records and applicable obligations with the responsible privacy team. Delete eligible copies and restrict retained records to the documented purpose and duration. Track derived indexes, exports and restoration procedures. Record the decision without duplicating private content.

### 30.4 · Follow-up

**What happens if the audit sink fails during an approval?**

For high-impact effects require a durable audit intent before committing, often with a transactional outbox. If that fails, hold the action. Monitor delivery lag and reconcile external receipts against the internal ledger.

### 30.5 · Python

**Python exercise · Demonstrate atomic event and business writes.**

Use a local SQLite transaction. A duplicate event ID causes both writes in that transaction to roll back. Production still needs authenticated event fields, protected storage and reliable outbox delivery.

[s30.py](security_lab/s30.py)

```python
import sqlite3
from contextlib import closing

with closing(sqlite3.connect(":memory:", autocommit=False)) as db:
    with db:
        db.execute("CREATE TABLE actions (id TEXT PRIMARY KEY)")
        db.execute("CREATE TABLE outbox (event TEXT PRIMARY KEY, action TEXT)")
    def commit(action, event):
        with db:
            db.execute("INSERT INTO actions VALUES (?)", (action,))
            db.execute("INSERT INTO outbox VALUES (?,?)", (event, action))
    commit("a1","e1")
    try:
        commit("a2","e1")
    except sqlite3.IntegrityError:
        pass
    assert db.execute("SELECT id FROM actions").fetchall() == [("a1",)]
```
