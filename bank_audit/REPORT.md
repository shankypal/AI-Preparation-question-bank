# Independent interview bank audit

**Decision — use the corrected edition for interview preparation. Keep practical qualification open.** All seven major areas have substantial questions, explanations and additional applied rounds. The strongest reason to withhold full certification is that answering a design question does not demonstrate operating the design under failure.

[Practice offline](Review.html) · [Read the supplement](Supplement.md) · [Five worked cases](worked.md) · [Gap analysis](gap_analysis.csv) · [Approved baseline](edition/AI-Master-Syllabus.md) · [Exercises](lab/README.md)

## Scope and scoring

I indexed 2,183 numbered questions or coding tasks in 14 Markdown volumes against the 17 domains, 85 lessons and 272 objectives of master syllabus edition 1.0. Alternate formats, design briefs and standalone labs were excluded from that count. The [source register](sources.csv) records original hashes. [Question index](question_index.csv) line numbers refer to the originals. Open the matching file in edition by question ID after revisions.

The audit combines a full structural inventory, targeted reading of answers and code, review of overlap candidates and selected execution tests. It is not an independent line-by-line verification of 2,183 answers. Ratings indicate evidence **before additions**.

- **Direct** means a question and its explanation support a central task of that objective. A technology label alone earns no credit. Direct evidence can still leave secondary skills untested.
- **Partial** means the treatment lacks a material decision, explanation, failure test or requested deliverable.
- **Gap** means I found no focused interview treatment of the central task. Related references may cover neighboring concepts.

The CSV retains one row per objective. The main question, missing depth and reference IDs are shared across each lesson. Count each round once. The references are starting points for review, not separate proof for every clause. There are **85 additional lesson rounds and 26 tool decisions**. Five rewritten questions replace existing items. This gives 2,294 question slots in the revised collection. The five worked cases deepen those rounds and are excluded from the count.

## Coverage before remediation


|Domain|Area|Direct|Partial|Gap|
|---|---|---:|---:|---:|
|1. AI, machine learning and deep learning|Generative AI|1|13|2|
|2. Generative AI and large language models|Generative AI|8|8|0|
|3. Transformer architecture and NLP|Generative AI|9|6|1|
|4. Prompt engineering and context engineering|Prompt engineering|14|2|0|
|5. RAG and advanced RAG|RAG|12|4|0|
|6. Embeddings and vector databases|RAG|10|6|0|
|7. Agentic AI and multi-agent systems|Agentic AI|12|4|0|
|8. MCP and A2A protocols|Agentic AI|13|3|0|
|9. Fine-tuning and model optimization|Fine-tuning|12|4|0|
|10. LLMOps and MLOps|LLMOps|10|6|0|
|11. Python and AI backend engineering|Python|8|8|0|
|12. AI frameworks and libraries|Frameworks|10|6|0|
|13. AI security and responsible AI|Security|13|3|0|
|14. AI evaluation and observability|LLMOps|12|4|0|
|15. Cloud, infrastructure and deployment|LLMOps|8|8|0|
|16. AI system design and architecture|AI system design|10|5|1|
|17. Real-world AI projects and troubleshooting|AI system design|11|4|1|

|Importance|Direct|Partial|Gap|
|---|---:|---:|---:|
|Critical|113|48|2|
|High|53|39|2|
|Medium|7|7|1|

## What changed across the seven areas

|Area|Evidence to ask for in the revised bank|Still needs independent demonstration|
|---|---|---|
|Generative AI|1.1 and 1.4 compare expected loss with delayed reward. 3.1 tests multilingual alignment. Run the causal mask negative control in quantitative.py.|Repeat the tokenizer comparison on representative multilingual data and benchmark generation on target hardware.|
|Agentic AI|7–8 require recovery and protocol decisions. operations.py rejects duplicate terminal effects and checks tenant scope.|Disconnect a real cross-vendor client mid-task and reconcile a committed side effect.|
|LLMOps|10, 14 and 15 connect release gates to instrumentation. The revised evaluation lab rejects missing required scores.|Exercise a live canary rollback and demonstrate recovery against measured objectives.|
|Prompt engineering|4.4 isolates prompt and retrieval changes with a factorial experiment. The fixture has zero interaction.|Repeat across fresh held-out cases with uncertainty and a locked judge.|
|RAG|5–6 include ingestion loss and index migration. A synthetic scan is rejected and an incompatible release is rolled back.|Measure filtered recall against exact search on a representative authorized corpus.|
|Fine-tuning|9 covers objective selection and deployment. The CPU lab demonstrates tied rewards and checks adapter parity on synthetic events.|Train a real adapter, compare a frozen baseline, test forgetting and profile peak accelerator memory.|
|AI system design|16.5 models a simultaneous outage and tenfold load. 17.4 reconciles a generated report to its ledger.|Load-test the admission plan, verify database roles and record queue age during recovery.|

## Findings against all 13 checks

1. **Concepts** — The missing decision math in 1.1.2 and sequential control in 1.4.1 matter because the cheapest immediate action can maximize eventual loss. See the first two [worked cases](worked.md).
2. **Subtopics** — 3.1.1 needed Unicode offsets and a lexical baseline. 16.5.3 needed concurrent failures. 17.4.1 needed constrained text-to-SQL and independent validation. These are the other three focused gaps.
3. **Frameworks** — A historical framework comparison did not teach a migration. The supplement asks about Microsoft Agent Framework and durable state boundaries. Compare the original K6 discussion with the new checkpoint decision before replacing a runtime. [Framework and library rounds](Supplement.md)
4. **Libraries** — Added choices around scikit-learn pipelines, document parsing, late interaction, vector indexes, fairness analysis, policy and serving tools. [Tool inventory](tool_inventory.csv) lists syllabus wording and literal matches in numbered blocks. Aliases, combined names and standalone code can cause false negatives. A hit is a search aid only. Use a demonstrated API decision, failure and test to award credit.
5. **Currency** — The dedicated MCP volume and three applied designs disagreed. Corrected design 6, project 4 and cloud architecture 3 in the edition. Retained historically accurate retirement notes and cloud search aliases. See the official checks below.
6. **Technical errors** — The evaluation lab could select different documents for context and metrics, label arbitrary k as 3, demand every permitted tool and silently exclude undefined required faithfulness. The revised scorer aligns the selected documents, labels k correctly, separates allowed from required actions and blocks missing required scores. B62 now accommodates Redis byte keys as well as mock strings.
7. **Duplicates** — See the disposition table. Five rewrites preserve numbering. A shared interview format is useful when it elicits different implementation choices.
8. **Practical depth** — 192 blocks below 25 estimated answer words were review leads only. B32 was a stronger warning. Its original fast producer filled the queue before draining was possible, so it failed to distinguish healthy and stalled clients. The replacement compares controlled sinks and separately checks WebSocket delivery.
9. **Coding** — [New labs](lab/README.md) include executable counterexamples for incorrect join grain, future-data leakage, mask errors, late events and unstable metric interpretation. Use the supplied run logs to check outcomes.
10. **Architecture** — Require the candidate to draw the fallback admission path, assign ownership of durable state, budget capacity and calculate backlog recovery. See case 4 and D12.1.
11. **Security** — Recheck authorization on reconnect and on every tool invocation. Bind reads to authenticated tenant scope and test denied writes. An allowed tool can still receive an unauthorized object ID. Require an audit event without credentials. [MCP authorization](https://modelcontextprotocol.io/specification/latest/basic/authorization) and [OWASP LLM risks](https://genai.owasp.org/llm-top-10/)
12. **Production** — A fixed average hides a p95 increase from 3 to 4.8 seconds while cost per success doubles. Ask for retry counts, input size, success denominators and route-specific tails before adding capacity. See decisions-run.txt in lab.
13. **Advanced follow-ups** — Each lesson has a scored stretch task. Award 0 for a label, 1 for a mechanism, 2 for a justified implementation and 3 for evidence including a failure control and recovery condition. A cross-tenant disclosure or unapproved irreversible action blocks an operational pass regardless of total.

## Overlap decisions

[Candidate pairs](overlap_candidates.csv) use normalized equality or token-set Jaccard similarity of at least 0.60 after stopword removal. Of 1,593 candidates, 1,587 are within the framework volume, where repeated stems compare different subjects. Retain these as a comparison grid and sample one tool per family during a live interview. This screen cannot exclude paraphrases with little vocabulary in common.

|Original pair|Decision in edition|
|---|---|
|P25.1 and R18.2|One exact normalized repeat. R18.2 now tests exception preservation under compression.|
|F5.1 and L13.1|F5.1 probes reward model length bias.|
|E15.4 and S28.4|E15.4 asks how aggregate metrics hide a subgroup disparity.|
|D12.1 and K16.7|D12.1 requires a zone-loss capacity calculation.|
|E5.1 and L25.2|E5.1 tests interaction between a retriever and a generator.|
|L17.1 and O29.1|Keep both. Explain inference stages first and diagnose a workload bottleneck second.|

B55 counts duplicate retrieval slots while E11.1 uses distinct documents. Both conventions can be meaningful. For [A,A,B] with relevant documents A and B, counting unique hits in the raw first two slots gives recall 0.5. Deduplicating before selecting two gives 1.0. Specify the convention before comparing runs.

## Version-sensitive checks · 28 December 2026

These checks use primary documentation. Pin versions in deployments because latest links can move.

- For MCP 2026-07-28, convey protocol version and capabilities per request. A client may use server/discover. Do not assume the old HTTP session identifier. For 2025-11-25, initialize and notifications/initialized precede normal operation. Distinguish the wire contract from an SDK convenience method. [MCP lifecycle](https://modelcontextprotocol.io/specification/latest/basic/lifecycle) · [MCP transport](https://modelcontextprotocol.io/specification/latest/basic/transports) · [MCP legacy](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle) · [FastMCP](https://gofastmcp.com/getting-started/welcome)
- For remote protected MCP servers validate the intended resource audience. Discovery does not grant execution rights. A2A task state, artifacts and event delivery are separate concerns from MCP tool invocation. Check the selected binding before relying on streaming. [MCP authorization](https://modelcontextprotocol.io/specification/latest/basic/authorization) · [A2A specification](https://a2a-protocol.org/latest/specification/) · [A2A binding](https://a2a-protocol.org/latest/specification/)
- Preserve AutoGen for maintenance interviews. Its repository was archived on 20 November 2026. Evaluate migration separately and test checkpoint compatibility. LangGraph resumes by restarting the interrupted node, so earlier writes require replay protection. [Microsoft AutoGen](https://github.com/microsoft/autogen) · [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/) · [Agent checkpoints](https://learn.microsoft.com/en-us/agent-framework/user-guide/workflows/checkpoints) · [LangGraph interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts)
- TGI was archived on 21 March 2026. Keep it as a legacy serving comparison. Treat disaggregated prefill as experimental in the referenced vLLM documentation and measure transfer cost. [Hugging Face TGI](https://github.com/huggingface/text-generation-inference) · [vLLM disaggregation](https://docs.vllm.ai/en/stable/features/disagg_prefill/)
- P19.8 correctly distinguishes the retired hosted Evals API and dashboard from evaluation as a practice. The hosted retirement date was 30 November 2026. Keep provider-independent fixtures. [OpenAI Evals](https://developers.openai.com/api/docs/guides/evals)
- Retain Azure AI Foundry and Vertex AI as legacy lookup terms. Use the Microsoft Foundry and Google Gemini platform naming maps when checking product names. A rename alone does not establish an endpoint migration. [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/what-is-foundry) · [Google platform names](https://docs.cloud.google.com/gemini/platform/name-changes)
- Selective filtering can reduce approximate search yield. Check pgvector version and iterative scan settings from 0.8.0 onward before changing index type. Compare with exact authorized results. [pgvector](https://github.com/pgvector/pgvector)
- A disruption budget constrains voluntary eviction and cannot guarantee zone survival. A startup probe can protect a slow model load from premature liveness checks. [Kubernetes disruption budgets](https://kubernetes.io/docs/concepts/workloads/pods/disruptions/) · [Kubernetes startup probes](https://kubernetes.io/docs/concepts/configuration/liveness-readiness-startup-probes/)
- Pin GenAI semantic convention revisions in traces. Aggregated histogram quantiles are estimates. Keep bucket boundaries around the service target and avoid averaging replica percentiles. [OpenTelemetry GenAI](https://opentelemetry.io/docs/specs/semconv/gen-ai/) · [Prometheus histogram quantiles](https://prometheus.io/docs/prometheus/latest/querying/functions/)
- Equal rewards within a group provide no relative ranking. The lab demonstrates centered reward scaling only. For PyTorch scaled dot product attention a boolean True allows participation. Test the mask at the actual API boundary. [TRL GRPO](https://huggingface.co/docs/trl/en/grpo_trainer) · [PyTorch SDPA](https://docs.pytorch.org/docs/stable/generated/torch.nn.functional.scaled_dot_product_attention.html)

## Verification boundary

Local checks passed for 64 backend exercises, 30 security checks, 10 evaluation tests and the monitoring self-test. The audit also ran the synthetic operations, decisions and quantitative labs. A deliberately blocked evaluation candidate is expected. A passing unit test validates its fixture only. Cloud deployments, paid model calls, GPU training and live cross-provider failover were outside these runs.

Original files remain unchanged. The ZIP contains revised Markdown, supporting labs, the audit, inventories and the offline practice page. Earlier HTML and ZIP editions remain historical. Reassess partial objectives against real artifacts before declaring mastery. Prioritize critical rows, then high and medium. Record a candidate's design, failing input, observed result and rollback condition for each promotion.
