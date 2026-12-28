# Generative AI and agentic AI
## Master syllabus · Edition 1.0

**Approved for question-bank development following an internal coverage review.** Target role — a software engineer with five years of experience who independently builds, deploys and supports AI applications. The emphasis is on engineering judgment, implementation and measurable outcomes. Specialist research topics provide stretch coverage.

## Reading the index

Each numbered group assigns difficulty and importance to every item beneath it. Framework and tool lists are examples for the domain. Select one stack for hands-on depth and compare alternatives on the same workload.

- **Beginner** — explain the mechanism and trace a small example.
- **Intermediate** — implement and test a working component independently.
- **Advanced** — diagnose failures and defend trade-offs under production constraints.
- **Expert** — evaluate competing designs under uncertainty or at scale.
- **Critical** — demonstrate independent competence with implementation or operational evidence.
- **High** — explain design choices and demonstrate at least one representative implementation.
- **Medium** — recognize the technique, its limitations and when specialist expertise is warranted.

## Domain index

- 1. AI, machine learning and deep learning
- 2. Generative AI and large language models
- 3. Transformer architecture and NLP
- 4. Prompt engineering and context engineering
- 5. RAG and advanced RAG
- 6. Embeddings and vector databases
- 7. Agentic AI and multi-agent systems
- 8. MCP and A2A protocols
- 9. Fine-tuning and model optimization
- 10. LLMOps and MLOps
- 11. Python and AI backend engineering
- 12. AI frameworks and libraries
- 13. AI security and responsible AI
- 14. AI evaluation and observability
- 15. Cloud, infrastructure and deployment
- 16. AI system design and architecture
- 17. Real-world AI projects and troubleshooting

## Preparation sequence

- **Foundations** — 11, 1, 3, 2 and 4. Build a typed inference service and measure errors, latency and token use.
- **Grounding** — 6, 5 and 14. Compare lexical, dense and hybrid retrieval using the same judged examples.
- **Controlled actions** — 13, 7, 8 and 12. Demonstrate authorized actions, recovery and interoperability.
- **Production ownership** — 9, 10, 15, 16 and 17. Defend a release decision, exercise rollback and document an incident.

Apply security and evaluation throughout. For each project, distinguish personal contributions from team work and report measured results with workload size, baseline and limitations.

## 1. AI, machine learning and deep learning

**Frameworks and libraries** — scikit-learn, PyTorch, XGBoost, TensorFlow/Keras

**Tools and technologies** — NumPy, pandas, Jupyter, MLflow

### 1.1 Learning paradigms · Beginner · High

- **1.1.1 Core** — Symbolic rules, search and heuristics, supervised and unsupervised learning, reinforcement learning.
- **1.1.2 Depth** — Vectors, matrix products, conditional probability, expectation and variance.
- **1.1.3 Practice** — Map classification, regression, clustering and control to business losses.

### 1.2 Statistical learning · Intermediate · Critical

- **1.2.1 Core** — Linear and logistic models, trees, boosting, k-means and PCA.
- **1.2.2 Depth** — Time and group splits, leakage, imbalance, regularization, bias and variance.
- **1.2.3 Practice** — Build a preprocessing pipeline and compare precision, recall, PR-AUC and calibration.

### 1.3 Neural training · Advanced · High

- **1.3.1 Core** — MLPs, CNNs, recurrent networks, activations and normalization.
- **1.3.2 Depth** — Backpropagation, cross-entropy, AdamW, schedules, dropout and gradient clipping.
- **1.3.3 Practice** — Diagnose divergent loss with gradient norms and a tiny overfit test.

### 1.4 Decision systems · Expert · Medium

- **1.4.1 Core** — Markov decision processes, rewards, value functions and exploration.
- **1.4.2 Depth** — Selection bias, distribution shift, uncertainty and abstention.
- **1.4.3 Practice** — Compare a learned policy with a fixed threshold under delayed feedback.

### 1.5 Architecture and production scenario · Advanced · Critical

- **1.5.1 Architecture** — Separate offline feature fitting from online scoring.
- **1.5.2 Production** — Check feature parity, label delay and drift against a baseline.
- **1.5.3 Scenario** — A fraud classifier improves accuracy while missing costly cases.
- **1.5.4 Evidence** — Threshold report by cohort with expected loss and rollback criteria.

## 2. Generative AI and large language models

**Frameworks and libraries** — Hugging Face Transformers, Diffusers, provider SDKs

**Tools and technologies** — Ollama, model cards, tokenizer viewers

### 2.1 Generative objectives · Beginner · High

- **2.1.1 Core** — Discriminative versus generative models, autoregression and next-token prediction.
- **2.1.2 Depth** — Pretraining, instruction tuning, alignment and in-context learning.
- **2.1.3 Practice** — Trace tokens through logits, softmax and a stop condition.

### 2.2 Decoding and contracts · Intermediate · Critical

- **2.2.1 Core** — Greedy, beam, temperature, top-k and nucleus sampling.
- **2.2.2 Depth** — Context limits, finish reasons, refusals and structured outputs.
- **2.2.3 Practice** — Compare repeated runs for validity, diversity, tokens and cost.

### 2.3 Multimodal generation · Advanced · High

- **2.3.1 Core** — VAEs, GANs, diffusion, image encoders and vision-language models.
- **2.3.2 Depth** — Speech recognition, synthesis, audio streaming and modality alignment.
- **2.3.3 Practice** — Benchmark scans and audio against text-only baselines with noisy inputs.

### 2.4 Model selection · Expert · Medium

- **2.4.1 Core** — Dense and mixture-of-experts models, small models and reasoning budgets.
- **2.4.2 Depth** — Hosted versus open weights, licensing, distillation and domain shift.
- **2.4.3 Practice** — Estimate quality gains per additional second of inference.

### 2.5 Architecture and production scenario · Advanced · Critical

- **2.5.1 Architecture** — Route easy requests locally and escalate uncertain cases to a stronger model.
- **2.5.2 Production** — Pin model revisions and track truncation, safety and spend per completed task.
- **2.5.3 Scenario** — An invoice extractor emits valid JSON with invented amounts.
- **2.5.4 Evidence** — Field-level accuracy and abstention curves for two model families.

## 3. Transformer architecture and NLP

**Frameworks and libraries** — Transformers, tokenizers, spaCy, SentencePiece

**Tools and technologies** — PyTorch profiler, tiktoken, attention visualizers

### 3.1 Text representation · Beginner · High

- **3.1.1 Core** — Unicode normalization, lexical features, n-grams and TF-IDF.
- **3.1.2 Depth** — BPE, WordPiece, unigram models, special tokens and subwords.
- **3.1.3 Practice** — Measure token expansion and offset alignment across languages.

### 3.2 Transformer blocks · Intermediate · Critical

- **3.2.1 Core** — Query, key and value projections, scaled dot products and multiple heads.
- **3.2.2 Depth** — Causal and padding masks, residuals, LayerNorm, RMSNorm and feed-forward layers.
- **3.2.3 Practice** — Trace tensor shapes and test that future tokens cannot affect earlier logits.

### 3.3 Architecture families · Advanced · High

- **3.3.1 Core** — Encoder-only, decoder-only, encoder-decoder and cross-attention.
- **3.3.2 Depth** — Masked versus causal learning, pooling, tagging, translation and summarization.
- **3.3.3 Practice** — Choose a backbone for entity extraction and evaluate span F1.

### 3.4 Long sequences · Expert · Medium

- **3.4.1 Core** — Sinusoidal positions, RoPE, relative bias and sliding windows.
- **3.4.2 Depth** — Grouped-query attention, FlashAttention, KV caches and state-space hybrids.
- **3.4.3 Practice** — Estimate memory by layer, head count, sequence length and precision.

### 3.5 Architecture and production scenario · Advanced · Critical

- **3.5.1 Architecture** — Separate tokenization, prefill and incremental decoding.
- **3.5.2 Production** — Test padding, chat templates and positional limits on every model change.
- **3.5.3 Scenario** — Batched outputs regress only on mixed-length prompts.
- **3.5.4 Evidence** — Mask tests and a memory profile separating prefill from decode.

## 4. Prompt engineering and context engineering

**Frameworks and libraries** — Jinja2, Pydantic, DSPy, Instructor

**Tools and technologies** — JSON Schema, promptfoo, token counters

### 4.1 Instruction design · Beginner · Critical

- **4.1.1 Core** — Task boundaries, message roles, audience and constraints.
- **4.1.2 Depth** — Zero-shot, few-shot, counterexamples and explicit abstention.
- **4.1.3 Practice** — Build a versioned extraction template with representative edge cases.

### 4.2 Output control · Intermediate · Critical

- **4.2.1 Core** — Typed responses, enums, tool arguments and grammar constraints.
- **4.2.2 Depth** — Schema validation, semantic checks, refusal handling and bounded repair.
- **4.2.3 Practice** — Reject plausible records that violate cross-field invariants.

### 4.3 Context assembly · Advanced · Critical

- **4.3.1 Core** — Rank instructions, history, evidence, memory and tool results.
- **4.3.2 Depth** — Token budgets, deduplication, compression, recency and lost-in-the-middle effects.
- **4.3.3 Practice** — Measure answer quality while varying evidence order and reserved output space.

### 4.4 Prompt optimization · Expert · High

- **4.4.1 Core** — Task decomposition, verification passes and example selection.
- **4.4.2 Depth** — Automated optimization, held-out tests, model portability and cache locality.
- **4.4.3 Practice** — Run ablations separating example quality from prompt length.

### 4.5 Architecture and production scenario · Advanced · Critical

- **4.5.1 Architecture** — Use a context builder with explicit provenance and trust levels.
- **4.5.2 Production** — Log template hashes and redacted token counts with reversible releases.
- **4.5.3 Scenario** — Long conversations lose an earlier customer constraint.
- **4.5.4 Evidence** — Replay suite covering omissions, conflicting evidence and unsafe instructions.

## 5. RAG and advanced RAG

**Frameworks and libraries** — LlamaIndex, Haystack, LangChain, Docling

**Tools and technologies** — Tesseract, OpenSearch, Neo4j, object storage

### 5.1 Grounded generation · Beginner · Critical

- **5.1.1 Core** — Corpus selection, retrieval, augmentation and generation.
- **5.1.2 Depth** — Evidence spans, source identifiers, citations and no-answer cases.
- **5.1.3 Practice** — Build a lexical baseline and verify each citation against its source.

### 5.2 Ingestion · Intermediate · Critical

- **5.2.1 Core** — OCR, layout, tables, headings, metadata and canonical IDs.
- **5.2.2 Depth** — Fixed, recursive, semantic and parent-child chunking with overlap.
- **5.2.3 Practice** — Compare chunk boundaries on tables and multi-section documents.

### 5.3 Retrieval pipelines · Advanced · Critical

- **5.3.1 Core** — Query rewriting, multi-query expansion, HyDE and metadata filters.
- **5.3.2 Depth** — BM25 plus dense search, reciprocal rank fusion, cross-encoder reranking and packing.
- **5.3.3 Practice** — Attribute failures to retrieval, ranking or generation using oracle evidence.

### 5.4 Adaptive retrieval · Expert · High

- **5.4.1 Core** — Multi-hop decomposition, GraphRAG, hierarchical summaries and corrective retrieval.
- **5.4.2 Depth** — Agent-directed search, multimodal retrieval, freshness and conflicting authorities.
- **5.4.3 Practice** — Compare graph and flat retrieval on relationship-heavy tasks under equal budgets.

### 5.5 Architecture and production scenario · Advanced · Critical

- **5.5.1 Architecture** — Separate asynchronous indexing from permission-aware online retrieval.
- **5.5.2 Production** — Propagate updates, revocations and deletes through indexes and caches.
- **5.5.3 Scenario** — A policy bot cites a superseded handbook after a successful sync.
- **5.5.4 Evidence** — Versioned lineage trace and a stale-document regression test.

## 6. Embeddings and vector databases

**Frameworks and libraries** — Sentence Transformers, FAISS, hnswlib, ColBERT

**Tools and technologies** — pgvector, Qdrant, Milvus, Weaviate, Pinecone

### 6.1 Vector semantics · Beginner · High

- **6.1.1 Core** — Sparse, dense and contextual representations, pooling and dimensions.
- **6.1.2 Depth** — Cosine, inner product, Euclidean distance and normalization.
- **6.1.3 Practice** — Compare rankings before and after unit normalization.

### 6.2 Embedding quality · Intermediate · Critical

- **6.2.1 Core** — Bi-encoders, asymmetric query and document prefixes, multilingual models.
- **6.2.2 Depth** — Contrastive learning, hard negatives, false negatives and domain adaptation.
- **6.2.3 Practice** — Build a judged query set and compare recall across languages.

### 6.3 Approximate search · Advanced · Critical

- **6.3.1 Core** — Exact k-nearest neighbors, HNSW graphs, IVF partitions and product quantization.
- **6.3.2 Depth** — Graph connectivity, search breadth, probes, prefilters and postfilters.
- **6.3.3 Practice** — Benchmark recall against brute force at fixed p95 latency.

### 6.4 Distributed indexes · Expert · High

- **6.4.1 Core** — Sharding, replication, consistency, compaction and hot partitions.
- **6.4.2 Depth** — Late interaction, multivectors, scalar quantization and disk-backed search.
- **6.4.3 Practice** — Estimate index memory and test selective filters under concurrent updates.

### 6.5 Architecture and production scenario · Advanced · Critical

- **6.5.1 Architecture** — Keep embedding revision, similarity function and namespace in one index contract.
- **6.5.2 Production** — Dual-write, backfill, shadow-read and switch aliases with rollback.
- **6.5.3 Scenario** — A new embedding model silently degrades search despite matching dimensions.
- **6.5.4 Evidence** — Migration checklist with parity, freshness and isolation tests.

## 7. Agentic AI and multi-agent systems

**Frameworks and libraries** — LangGraph, Google ADK, OpenAI Agents SDK, CrewAI

**Tools and technologies** — Temporal, Redis, PostgreSQL, sandbox runtimes

### 7.1 Agency boundaries · Beginner · Critical

- **7.1.1 Core** — Fixed workflows, routers, autonomous loops and tool selection.
- **7.1.2 Depth** — Observations, actions, terminal states and explicit success criteria.
- **7.1.3 Practice** — Compare a deterministic workflow with an agent on the same task.

### 7.2 Tools and state · Intermediate · Critical

- **7.2.1 Core** — Typed tools, validation, session state and persistent checkpoints.
- **7.2.2 Depth** — Short-term history, episodic and semantic memory, consent and forgetting.
- **7.2.3 Practice** — Resume a paused workflow after human approval without repeating a write.

### 7.3 Planning and coordination · Advanced · Critical

- **7.3.1 Core** — ReAct, plan-and-execute, verifier loops and replanning.
- **7.3.2 Depth** — Supervisor-worker, peer handoffs, shared state, parallel fan-out and conflict resolution.
- **7.3.3 Practice** — Compare single and multiple agents on completion, cost and coordination errors.

### 7.4 Reliable autonomy · Expert · High

- **7.4.1 Core** — Durable execution, event histories, compensation and idempotency.
- **7.4.2 Depth** — Cycle detection, step limits, timeouts, budget propagation and escalation.
- **7.4.3 Practice** — Inject failure between an external side effect and checkpoint persistence.

### 7.5 Architecture and production scenario · Advanced · Critical

- **7.5.1 Architecture** — Separate model proposals from policy checks and an authorized executor.
- **7.5.2 Production** — Trace state transitions, cap privileges and support immediate cancellation.
- **7.5.3 Scenario** — A refund workflow retries after a timeout and risks a duplicate credit.
- **7.5.4 Evidence** — Replayable event log and proof of one business effect per request.

## 8. MCP and A2A protocols

**Frameworks and libraries** — MCP Python SDK, FastMCP, A2A SDKs

**Tools and technologies** — MCP Inspector, JSON-RPC, HTTP, OAuth, JSON Schema

### 8.1 Protocol boundaries · Beginner · High

- **8.1.1 Core** — Model Context Protocol hosts, clients and servers.
- **8.1.2 Depth** — Agent2Agent clients, remote agents, skills and Agent Cards.
- **8.1.3 Practice** — Map a document lookup and delegated review to their respective contracts.

### 8.2 MCP integration · Intermediate · High

- **8.2.1 Core** — Initialization, capability negotiation, discovery and invocation.
- **8.2.2 Depth** — Tools, resources, prompts, stdio and Streamable HTTP.
- **8.2.3 Practice** — Expose a read-only resource and typed lookup tool with error tests.

### 8.3 A2A lifecycle · Advanced · Critical

- **8.3.1 Core** — Discovery, messages, parts, context identifiers, tasks and artifacts.
- **8.3.2 Depth** — Streaming, polling, push notifications, cancellation and input requests where supported.
- **8.3.3 Practice** — Persist a remote task and reconcile interrupted status updates.

### 8.4 Interoperability · Expert · High

- **8.4.1 Core** — Version negotiation, optional extensions and transport bindings.
- **8.4.2 Depth** — Scoped authorization, audience checks, delegated identity and callback verification.
- **8.4.3 Practice** — Test incompatible capabilities, expired grants and duplicate notifications.

### 8.5 Architecture and production scenario · Advanced · Critical

- **8.5.1 Architecture** — Use MCP for tool access within a worker and A2A across independently operated agents.
- **8.5.2 Production** — Pin protocol profiles and validate remote discovery metadata before use.
- **8.5.3 Scenario** — A remote review completes after the requesting client disconnects.
- **8.5.4 Evidence** — Sequence diagram and contract tests for reconnect, cancellation and artifact access.

## 9. Fine-tuning and model optimization

**Frameworks and libraries** — PEFT, TRL, Accelerate, DeepSpeed, bitsandbytes

**Tools and technologies** — Weights & Biases, Axolotl, llama.cpp

### 9.1 Adaptation choices · Beginner · High

- **9.1.1 Core** — Prompting, retrieval, continued pretraining and supervised fine-tuning.
- **9.1.2 Depth** — Behavior versus knowledge gaps, dataset rights and baseline quality.
- **9.1.3 Practice** — Classify failure examples before choosing a training intervention.

### 9.2 Training data · Intermediate · High

- **9.2.1 Core** — Instruction pairs, chat formatting, loss masks and sequence packing.
- **9.2.2 Depth** — Deduplication, synthetic data review, held-out splits and contamination.
- **9.2.3 Practice** — Run a small supervised experiment and inspect token-level labels.

### 9.3 Efficient tuning · Advanced · High

- **9.3.1 Core** — Full tuning, adapters, LoRA rank, scaling, target modules and QLoRA.
- **9.3.2 Depth** — Mixed precision, gradient accumulation, checkpointing, FSDP and ZeRO.
- **9.3.3 Practice** — Profile peak memory and compare adapter quality with the base model.

### 9.4 Alignment and compression · Expert · Medium

- **9.4.1 Core** — Preference pairs, reward modeling, RLHF, PPO, DPO and GRPO.
- **9.4.2 Depth** — Reward hacking, forgetting, distillation, pruning, GPTQ and AWQ.
- **9.4.3 Practice** — Compare quantized and aligned variants for safety, quality and throughput.

### 9.5 Architecture and production scenario · Advanced · Critical

- **9.5.1 Architecture** — Separate immutable base weights, adapters, tokenizer and serving configuration.
- **9.5.2 Production** — Gate merges on regressions and retain a known-good model bundle.
- **9.5.3 Scenario** — A tuned support model adopts the right tone but loses factual accuracy.
- **9.5.4 Evidence** — Training manifest and slice-level comparison against the untuned baseline.

## 10. LLMOps and MLOps

**Frameworks and libraries** — MLflow, Kubeflow, Airflow, Dagster, Feast

**Tools and technologies** — DVC, lakeFS, GitHub Actions, Argo CD

### 10.1 Asset lifecycle · Beginner · High

- **10.1.1 Core** — Data, code, feature, prompt, model and index versions.
- **10.1.2 Depth** — Lineage, environment locks, ownership and approval records.
- **10.1.3 Practice** — Reproduce a production response configuration from a release ID.

### 10.2 Pipeline automation · Intermediate · Critical

- **10.2.1 Core** — Data contracts, validation, feature stores and training pipelines.
- **10.2.2 Depth** — CI unit, integration, contract, evaluation and smoke tests.
- **10.2.3 Practice** — Fail a build on schema drift or retrieval regression.

### 10.3 Release engineering · Advanced · Critical

- **10.3.1 Core** — Registries, artifact promotion, shadowing, canaries and blue-green rollout.
- **10.3.2 Depth** — Feature flags, compatibility matrices, rollback and provider deprecation.
- **10.3.3 Practice** — Rehearse a coordinated prompt, model and index rollback.

### 10.4 Continuous improvement · Expert · High

- **10.4.1 Core** — Covariate, concept and behavior drift, delayed labels and feedback bias.
- **10.4.2 Depth** — Refresh versus retrain triggers, champion-challenger testing and error budgets.
- **10.4.3 Practice** — Design a review loop that quarantines unverified feedback.

### 10.5 Architecture and production scenario · Advanced · Critical

- **10.5.1 Architecture** — Promote a signed release manifest across isolated development, staging and production environments.
- **10.5.2 Production** — Assign on-call ownership and maintain incident, recovery and spend runbooks.
- **10.5.3 Scenario** — An unchanged prompt degrades after an upstream model update.
- **10.5.4 Evidence** — Reproducible release diff and tested rollback procedure.

## 11. Python and AI backend engineering

**Frameworks and libraries** — FastAPI, Starlette, Pydantic, SQLAlchemy, asyncio

**Tools and technologies** — pytest, Ruff, mypy, uv, HTTPX, Redis, Celery

### 11.1 Python foundations · Beginner · Critical

- **11.1.1 Core** — Collections, complexity, mutability, typing, iterators and generators.
- **11.1.2 Depth** — Decorators, context managers, exceptions and dependency injection.
- **11.1.3 Practice** — Implement a lazy document reader with deterministic cleanup.

### 11.2 API engineering · Intermediate · Critical

- **11.2.1 Core** — REST contracts, validation, authentication, pagination and versioning.
- **11.2.2 Depth** — SSE, WebSockets, streaming parsers, cancellation and partial responses.
- **11.2.3 Practice** — Stream typed events and stop upstream work on disconnect.

### 11.3 Concurrency and persistence · Advanced · Critical

- **11.3.1 Core** — Event loops, task groups, semaphores, threads, processes and GIL implications.
- **11.3.2 Depth** — Connection pools, transactions, queues, backpressure and dead letters.
- **11.3.3 Practice** — Bound concurrent embedding jobs and recover failed batches.

### 11.4 Resilient services · Expert · High

- **11.4.1 Core** — Deadlines, retry budgets, jitter, circuit breakers and bulkheads.
- **11.4.2 Depth** — Idempotency keys, transactional outbox, cache stampedes and load shedding.
- **11.4.3 Practice** — Load-test slow dependencies and verify bounded queue growth.

### 11.5 Architecture and production scenario · Advanced · Critical

- **11.5.1 Architecture** — Keep request handlers thin and isolate provider adapters, domain services and background workers.
- **11.5.2 Production** — Use structured logs, correlation IDs, contract mocks and graceful shutdown.
- **11.5.3 Scenario** — Streaming stalls under load while CPU remains low.
- **11.5.4 Evidence** — Event-loop lag, pool utilization and a reproducible concurrency test.

## 12. AI frameworks and libraries

**Frameworks and libraries** — PyTorch, JAX, Transformers, LangChain, LlamaIndex, Haystack

**Tools and technologies** — LiteLLM, Hugging Face Hub, ONNX Runtime, LangSmith

### 12.1 Stack selection · Beginner · High

- **12.1.1 Core** — Tensor libraries, model hubs, tokenizers and inference pipelines.
- **12.1.2 Depth** — Native SDKs, local runtimes and provider gateways.
- **12.1.3 Practice** — Implement a minimal model call and record its actual request contract.

### 12.2 Application composition · Intermediate · High

- **12.2.1 Core** — Prompt templates, retrievers, document loaders and output parsers.
- **12.2.2 Depth** — Runnable chains, indexing pipelines and dependency boundaries.
- **12.2.3 Practice** — Build the same grounded extraction task with an SDK and a framework.

### 12.3 Agent runtimes · Advanced · High

- **12.3.1 Core** — LangGraph state graphs, Pydantic AI typed dependencies and ADK tools.
- **12.3.2 Depth** — Microsoft Agent Framework, CrewAI roles, SDK handoffs and human interrupts.
- **12.3.3 Practice** — Compare checkpoint semantics, tracing and failure recovery.

### 12.4 Portability and maintenance · Expert · Medium

- **12.4.1 Core** — DSPy optimization, custom components and model capability discovery.
- **12.4.2 Depth** — Provider-specific tool semantics, streaming differences and abstraction leaks.
- **12.4.3 Practice** — Replace a backend while preserving observable behavior through contract fixtures.

### 12.5 Architecture and production scenario · Advanced · High

- **12.5.1 Architecture** — Own application interfaces for generation, retrieval, tools and telemetry.
- **12.5.2 Production** — Pin dependencies, test upgrades and record licenses and maintenance risk.
- **12.5.3 Scenario** — A framework upgrade changes streamed tool argument assembly.
- **12.5.4 Evidence** — Compatibility matrix and migration test using captured sanitized events.

## 13. AI security and responsible AI

**Frameworks and libraries** — NeMo Guardrails, Guardrails AI, Presidio, Fairlearn

**Tools and technologies** — OWASP GenAI guidance, NIST AI RMF, OPA, Vault, Garak

### 13.1 Trust and harm · Beginner · Critical

- **13.1.1 Core** — Assets, actors, data flows, trust boundaries and misuse cases.
- **13.1.2 Depth** — Bias, representational harms, explainability, transparency and human accountability.
- **13.1.3 Practice** — Map sensitive fields and affected groups to review owners.

### 13.2 Data protection · Intermediate · Critical

- **13.2.1 Core** — Least privilege, RBAC, ABAC, tenant boundaries and secret management.
- **13.2.2 Depth** — Consent, minimization, redaction, encryption, retention and deletion.
- **13.2.3 Practice** — Verify permissions before retrieval and test cross-tenant isolation.

### 13.3 Application defenses · Advanced · Critical

- **13.3.1 Core** — Direct and indirect prompt injection, unsafe output handling and excessive agency.
- **13.3.2 Depth** — Tool allowlists, argument policies, sandboxing, egress restrictions and approvals.
- **13.3.3 Practice** — Test that untrusted documents cannot authorize actions or expose secrets.

### 13.4 Governance and assurance · Expert · High

- **13.4.1 Core** — Data poisoning, dependency provenance, model integrity and resource exhaustion.
- **13.4.2 Depth** — Safety evaluations, fairness slices, residual risk, appeals and incident disclosure.
- **13.4.3 Practice** — Build a release risk register with evidence, owners and stop conditions.

### 13.5 Architecture and production scenario · Advanced · Critical

- **13.5.1 Architecture** — Place identity and policy enforcement outside model-generated decisions.
- **13.5.2 Production** — Audit sensitive actions with minimal retained content and rehearse revocation.
- **13.5.3 Scenario** — A retrieved email requests an unauthorized change to payment details.
- **13.5.4 Evidence** — Denied-action trace, approval record and containment drill.

## 14. AI evaluation and observability

**Frameworks and libraries** — Ragas, DeepEval, Inspect AI, Phoenix, Langfuse

**Tools and technologies** — OpenTelemetry, Prometheus, Grafana, promptfoo

### 14.1 Measurement design · Beginner · Critical

- **14.1.1 Core** — Task success, gold sets, rubrics, edge cases and negative examples.
- **14.1.2 Depth** — Exact match, F1, ROUGE, semantic similarity and metric limitations.
- **14.1.3 Practice** — Build a stratified benchmark with explicit scoring rules.

### 14.2 Component evaluation · Intermediate · Critical

- **14.2.1 Core** — Recall@k, precision@k, MRR, nDCG and context precision.
- **14.2.2 Depth** — Faithfulness, answer relevance, citation entailment and abstention.
- **14.2.3 Practice** — Label whether errors originate in search, ranking or synthesis.

### 14.3 Agent and judge evaluation · Advanced · Critical

- **14.3.1 Core** — Tool choice, argument validity, final state, side effects and trajectory cost.
- **14.3.2 Depth** — LLM judge position bias, blinded comparisons, human agreement and calibration.
- **14.3.3 Practice** — Score alternate valid paths against the same final-state invariants.

### 14.4 Online evidence · Expert · High

- **14.4.1 Core** — Repeated trials, confidence intervals, paired bootstrap and power.
- **14.4.2 Depth** — A/B tests, guardrail metrics, selection effects and delayed outcomes.
- **14.4.3 Practice** — Define a release rule using uncertainty, severity and cohort regressions.

### 14.5 Architecture and production scenario · Advanced · Critical

- **14.5.1 Architecture** — Correlate request, retrieval, generation and tool spans with artifact revisions.
- **14.5.2 Production** — Track time to first token, inter-token latency, tail latency, errors and cost per success with redaction.
- **14.5.3 Scenario** — Offline scores rise while escalations increase for one language.
- **14.5.4 Evidence** — Cohort dashboard, annotated traces and a revised acceptance test.

## 15. Cloud, infrastructure and deployment

**Frameworks and libraries** — vLLM, SGLang, TensorRT-LLM, Ray Serve, KServe

**Tools and technologies** — Docker, Kubernetes, Helm, Terraform, NVIDIA DCGM

### 15.1 Cloud building blocks · Beginner · High

- **15.1.1 Core** — Compute, object storage, managed databases, queues and private networking.
- **15.1.2 Depth** — AWS Bedrock and SageMaker, Azure AI Foundry services, Google Vertex AI.
- **15.1.3 Practice** — Map an inference workload to one cloud with IAM and private connectivity.

### 15.2 Deployment patterns · Intermediate · Critical

- **15.2.1 Core** — Managed endpoints, containers, serverless, batch and edge inference.
- **15.2.2 Depth** — Health probes, cold starts, image versions, secret injection and autoscaling.
- **15.2.3 Practice** — Deploy a container and test readiness during model loading.

### 15.3 GPU serving · Advanced · High

- **15.3.1 Core** — VRAM sizing, weight precision, KV memory and continuous batching.
- **15.3.2 Depth** — Paged attention, prefix caching, speculative decoding and chunked prefill.
- **15.3.3 Practice** — Benchmark throughput and first-token latency across input lengths.

### 15.4 Capacity and recovery · Expert · High

- **15.4.1 Core** — Tensor, pipeline, data and expert parallelism, interconnect limits.
- **15.4.2 Depth** — Disaggregated prefill and decode, multi-zone failover, quotas and reserved capacity.
- **15.4.3 Practice** — Estimate replicas from measured service rates and simulate a zone loss.

### 15.5 Architecture and production scenario · Advanced · Critical

- **15.5.1 Architecture** — Separate API ingress, admission control, inference pools and storage.
- **15.5.2 Production** — Scale on queued tokens and latency, monitor GPU saturation and test recovery objectives.
- **15.5.3 Scenario** — A traffic burst causes GPU memory exhaustion despite stable request counts.
- **15.5.4 Evidence** — Capacity worksheet, load curves and a tested fallback configuration.

## 16. AI system design and architecture

**Frameworks and libraries** — FastAPI, Temporal, Kafka clients, gRPC

**Tools and technologies** — PostgreSQL, Redis, API gateways, OpenAPI, Mermaid

### 16.1 Requirements · Beginner · Critical

- **16.1.1 Core** — User journeys, quality targets, risk tiers and data boundaries.
- **16.1.2 Depth** — Throughput, latency percentiles, availability, freshness and unit economics.
- **16.1.3 Practice** — Translate a workload into measurable service objectives and constraints.

### 16.2 Reference architectures · Intermediate · Critical

- **16.2.1 Core** — Synchronous APIs, asynchronous workers, events and batch pipelines.
- **16.2.2 Depth** — Model gateways, routing, fallbacks, exact and semantic caching.
- **16.2.3 Practice** — Draw the request path and identify stale or unauthorized cache reuse.

### 16.3 Enterprise integration · Advanced · Critical

- **16.3.1 Core** — Multi-tenancy, identity propagation, data residency and isolated storage.
- **16.3.2 Depth** — Consistency, event ordering, sagas, schema evolution and human review.
- **16.3.3 Practice** — Trace a deletion through primary stores, indexes, memory and caches.

### 16.4 Trade-off analysis · Expert · High

- **16.4.1 Core** — Build versus buy, long context versus RAG, workflows versus agents.
- **16.4.2 Depth** — Peak concurrency, token economics, graceful degradation and disaster recovery.
- **16.4.3 Practice** — Model traffic growth and compare two designs against the same service targets.

### 16.5 Architecture and production scenario · Advanced · Critical

- **16.5.1 Architecture** — Distinguish control-plane configuration from data-plane execution and document trust boundaries.
- **16.5.2 Production** — Record architecture decisions, dependency limits, recovery time and acceptable data loss.
- **16.5.3 Scenario** — A provider outage coincides with a tenfold demand spike.
- **16.5.4 Evidence** — Annotated design, cost model, failure matrix and recovery drill.

## 17. Real-world AI projects and troubleshooting

**Frameworks and libraries** — FastAPI, LangGraph, LlamaIndex, pytest, Ragas

**Tools and technologies** — Locust, OpenTelemetry, Grafana, Docker Compose

### 17.1 Document extraction · Beginner · High

- **17.1.1 Core** — Invoices, OCR, schema validation, evidence coordinates and confidence.
- **17.1.2 Depth** — Missing fields, duplicate documents and review queues.
- **17.1.3 Practice** — Ship a small extractor and record field errors by document layout.

### 17.2 Enterprise knowledge assistant · Intermediate · Critical

- **17.2.1 Core** — Permission-aware ingestion, hybrid search, citations and feedback.
- **17.2.2 Depth** — Stale indexes, empty retrieval, multilingual queries and unsupported claims.
- **17.2.3 Practice** — Replay failed requests with saved retrieval results and verified evidence.

### 17.3 Transactional support agent · Advanced · Critical

- **17.3.1 Core** — CRM tools, ticket routing, approval gates and compensating actions.
- **17.3.2 Depth** — Looping, duplicate writes, missing state and dependency timeouts.
- **17.3.3 Practice** — Inject a worker crash and reconcile business state after recovery.

### 17.4 Analytics and voice systems · Expert · Critical

- **17.4.1 Core** — Read-only text-to-SQL, semantic layers, query limits and result verification.
- **17.4.2 Depth** — Streaming speech, turn detection, interruptions, latency budgets and handoff.
- **17.4.3 Practice** — Compare an incorrect aggregation incident with a delayed voice response using stage traces.

### 17.5 Architecture and production scenario · Advanced · Critical

- **17.5.1 Architecture** — Document end-to-end data flow, ownership, failure boundaries and human fallback for each project.
- **17.5.2 Production** — Triage impact, preserve sanitized evidence, mitigate, isolate the cause, verify recovery and prevent recurrence.
- **17.5.3 Scenario** — A release doubles cost per successful task while average latency appears unchanged.
- **17.5.4 Evidence** — Incident timeline, percentile breakdown, replay test and measured before-and-after results.

## Additional frameworks and emerging technologies

These additions fill gaps in the broad domain list. Priority reflects this role and is independent of vendor popularity.

- **Advanced · Critical · 7, 10, 13** — Durable agents and human intervention. Compare [LangGraph](https://docs.langchain.com/oss/python/langgraph/overview) checkpoints with Temporal workflow recovery. Verify the effect of replay on external writes.
- **Advanced · High · 8** — Protocol interoperability. Use the [MCP specification](https://modelcontextprotocol.io/specification/latest) and [A2A concepts](https://a2a-protocol.org/latest/topics/key-concepts/) to build a versioned capability matrix. Confirm lifecycle and transport behavior for the negotiated revision.
- **Advanced · High · 14** — Portable tracing. Map framework events to [OpenTelemetry GenAI conventions](https://opentelemetry.io/docs/specs/semconv/gen-ai/) and pin the schema revision. Test redaction before exporting spans.
- **Advanced · High · 5, 6** — Visual document retrieval with ColPali or ColQwen and late interaction. Compare page-image search with OCR on charts, tables and multilingual scans.
- **Expert · Medium · 9** — Verifiable rewards and group-relative training using [TRL](https://huggingface.co/docs/trl/main/example_overview). Check reward validity and generalization before adopting a more expensive training loop.
- **Advanced · High · 15** — [vLLM prefix caching](https://docs.vllm.ai/en/latest/features/automatic_prefix_caching/) and SGLang serving. Measure reuse under realistic traffic and isolate tenant caches.
- **Advanced · Critical · 13** — Agent permissions and output handling. Map the [OWASP GenAI risk catalog](https://genai.owasp.org/llm-top-10/) to preventive controls, owners and repeatable tests.
- **Expert · Medium · 7, 13, 17** — Browser and computer-use agents, isolated execution environments and multimodal action verification. Compare UI automation with structured APIs for reliability and auditability.

## Coverage audit and approval

**Scope check passed** — 17 domains, 85 numbered groups and 272 unique syllabus items. Each domain has four learning groups and one applied production group. Numbering is stable for later question mapping.

- Beginner — 51 items
- Intermediate — 51 items
- Advanced — 119 items
- Expert — 51 items
- Critical — 163 items
- High — 94 items
- Medium — 15 items

### Nine coverage checks

- **17/17** — Main topics — groups 1 through 4 in each domain.
- **17/17** — Detailed subtopics — Core and Depth in each learning group.
- **17/17** — Advanced concepts — groups 3 and 4.
- **17/17** — Frameworks and libraries — first domain inventory.
- **17/17** — Tools and technologies — second domain inventory.
- **17/17** — Practical implementation — four Practice items per domain.
- **17/17** — Architecture — group 5, item 1.
- **17/17** — Production engineering — group 5, item 2.
- **17/17** — Interview scenario and observable evidence — group 5, items 3 and 4.

### Cross-domain review

- **Data lifecycle** — ingestion and provenance in 5, index migration in 6, lineage in 10, deletion and consent in 13 and 16.
- **Failure isolation** — prompt in 4, retrieval in 5, workflow in 7, transport in 8, service in 11, infrastructure in 15 and incident review in 17.
- **Quality and cost** — measurement in 14, optimization in 9 and 15, release control in 10 and business trade-offs in 16.
- **Boundaries** — domain 12 assesses framework selection. Domain 7 owns orchestration behavior. Domain 8 owns interoperability. Domain 17 integrates these skills through project evidence.

**Review decision** — approved for the stated application engineering role. This review checks curriculum coverage and structure. It does not certify vendor proficiency or validate interview scoring. Vendor examples are illustrative. Recheck changing protocol and SDK versions before creating version-specific material. Interview questions and answers are deferred.

