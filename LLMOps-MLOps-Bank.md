# LLMOps and MLOps • Production engineering interview bank

44 topics • 220 interview questions • 32 tool and infrastructure guides • 5 simulated release cases

Each topic contains a conceptual question, implementation task, architecture decision, debugging exercise and production scenario. Numbers follow the requested order. Syllabus references point to the approved master index. Priorities are editorial guidance for an engineer with five years of experience.

Practice by stating the user impact, the observation that would distinguish competing causes, the safest reversible action and the evidence needed for recovery. Give credit for a correct mechanism, a concrete implementation, a measurable decision and an explicit failure boundary. Adapt sample answers to your own experience.

## Topic index

1. LLMOps fundamentals · Syllabus 10.1
2. MLOps versus LLMOps · Syllabus 10.1
3. LLM application lifecycle · Syllabus 10.1
4. Model deployment · Syllabus 15.2
5. Model serving · Syllabus 15.3
6. Model versioning · Syllabus 10.1
7. Prompt versioning · Syllabus 10.1
8. Dataset versioning · Syllabus 10.1
9. Experiment tracking · Syllabus 10.2
10. Offline evaluation · Syllabus 14.1
11. Online evaluation · Syllabus 14.4
12. LLM-as-a-Judge · Syllabus 14.3
13. RAG evaluation · Syllabus 14.2
14. Agent evaluation · Syllabus 14.3
15. Hallucination detection · Syllabus 14.2
16. Faithfulness · Syllabus 14.2
17. Answer relevancy · Syllabus 14.2
18. Retrieval precision and recall · Syllabus 14.2
19. Latency optimization · Syllabus 15.3
20. Throughput optimization · Syllabus 15.3
21. Token optimization · Syllabus 15.3
22. Cost optimization · Syllabus 15.4
23. Caching · Syllabus 16.2
24. Rate limiting · Syllabus 16.2
25. Load balancing · Syllabus 15.4
26. Retries and fallbacks · Syllabus 11.4
27. Batch inference · Syllabus 15.2
28. Streaming inference · Syllabus 15.2
29. GPU optimization · Syllabus 15.3
30. Model quantization · Syllabus 15.3
31. Observability · Syllabus 14.5
32. Distributed tracing · Syllabus 14.5
33. Logging and monitoring · Syllabus 14.5
34. Production incident management · Syllabus 17.5
35. CI/CD for LLM applications · Syllabus 10.2
36. Model drift · Syllabus 10.4
37. Data drift · Syllabus 10.4
38. A/B testing · Syllabus 14.4
39. Canary deployments · Syllabus 10.3
40. Blue-green deployments · Syllabus 10.3
41. AI governance · Syllabus 13.4
42. Security and compliance · Syllabus 13.3
43. Reliability and scalability · Syllabus 15.4
44. Disaster recovery · Syllabus 15.4

## End-to-end lifecycle and enterprise deployments

### 01 • Build, evaluate and promote

```text
Approved sources → Versioned datasets → Train or select model → Registry
Code + prompts + tools + index → Immutable release manifest → CI checks
Offline cases + safety fixtures → Paired evaluation → Approval → Canary
Canary outcomes → Promote, hold or revert → Record resolved deployment
```

A release manifest ties the container digest to model, adapter, template, tool and schema revisions, retrieval snapshot, evaluator and policy. The data team owns quality and provenance, ML engineering owns model evaluation, and platform engineering owns promotion and recovery. The product owner approves the outcome definition. A model update is only one possible trigger.

### 02 • Serve and observe

```text
Client → Identity + quota → Gateway → Authorized context builder
Context → Model router → Managed API or GPU pool → Output checks
Tool proposal → Policy + approval → Scoped executor → Receipt
Validated result → User → Delayed outcomes → Task ledger
All stages → Redacted telemetry → Metrics, traces, audits and alerts
```

Keep outcome, attempt and operation identifiers distinct. A retry increments attempts without creating another user task. A tool receipt proves a business effect independently of the response stream. Enforce access before retrieval and again before presenting cached content. Use the same absolute deadline through the request. Do not expose unverified claims while streaming high-impact responses.

### 03 • Detect, contain and learn

```text
Sentinel cases + live sample + mature outcomes → Cohort scorecards
SLO alerts + safety events + cost spikes → Incident command → Containment
Affected tasks → Reconcile effects → Verify recovery → Review failure
Approved redacted fixtures → New regression tests → Next candidate
```

Compute baseline and candidate metrics over comparable windows. Separate a change to the scoring system from a change to production output by regrading fixed examples. Store sampled failures only under approved retention rules. Promote reviewed cases into a development suite and preserve independent holdouts. Every incident should produce a reproducible test or monitored invariant with an owner.

### 04 • AWS support copilot

```text
Private ingress → Authenticated service → Scoped document retrieval
Gateway → Bedrock Converse or eligible SageMaker endpoint → Citation checks
Task events → Operations metrics + delayed ticket outcomes → Release gate
```

Use IAM roles for approved models and data stores. Compare Bedrock for managed foundation models with a SageMaker endpoint for a controlled custom artifact. Verify feature support and quotas for the selected region. For a SageMaker canary, use supported guardrails and CloudWatch alarms while independently checking answer support and business outcomes. A provider switch must preserve policy and schema.

### 05 • Kubernetes inference platform

```text
Terraform plan → Reviewed infrastructure → GPU and CPU node pools
Docker image → KServe or Ray Serve deployment → vLLM or SGLang runtime
Application spans → OpenTelemetry collector → Trace backend
Service metrics → Prometheus → Grafana dashboards and alerts
```

Choose a serving controller with a compatible runtime and establish which layer owns scaling. Keep CPU retrieval separate from GPU decoding. Benchmark admission by queued tokens and memory. Use minimum warm capacity for strict first-token objectives and isolate batch jobs. A synthetic CI Job in the lab exercises a release decision. It does not deploy a model.

### 06 • Regional managed deployments

```text
Policy router → Approved Azure deployment → Regional evaluation store
Policy router → Approved Google Cloud deployment → Regional evaluation store
Redacted aggregate outcomes → Portfolio review → Approved changes
```

For Azure AI Foundry estates, map resources to current Microsoft Foundry terminology and verify managed identity, deployment names and network boundaries. For Google Vertex AI estates, use Google’s current product-name mapping, service identities and regional model and evaluation availability. The branches represent independently approved workloads. Cross-cloud fallback is disabled unless equivalent data handling and capabilities are established.

## After deployment • on-call guide

### On-call scorecard

Count one final outcome per task and physical calls separately. Define the denominator before rollout. Track verified completion, unsupported claims, answerable-case refusal, unauthorized effects, retrieval recall, agent duplicate actions, p95 latency, queue age, model costs and review backlog. Include label availability and cohort size beside every quality metric. Alert on telemetry loss so silence cannot appear healthy.

### First 15 minutes

Confirm impact through a second signal. Name an incident lead, technical owner and communicator. Record start time, affected cohorts, last good release and suspected changes. Freeze risky promotions. Stop unauthorized effects immediately regardless of traffic volume. Use read-only mode, an approved fallback or a selective rollback. Communicate uncertainty and the next update time.

### Quality degradation

Replay the same query on both releases. Compare applicable source → eligible candidates → reranked list → final context → model output → validator → independent outcome. If verified context fixes the answer, investigate retrieval. If archived outputs change score with a new judge, investigate measurement. If a policy changed, update truth labels by effective date before retraining.

### Cost and latency

Start from tasks × calls per task × tokens per call × effective price, then add infrastructure, tool and review costs without double counting. Compare pooled and cohort unit costs. Trace queue, retrieval, prefill, decode and verification along the critical path. Limit retry amplification and pause backfills before lowering required quality controls. Check actual bills and outstanding usage reservations after containment.

### Security containment

Disable the smallest risky capability that stops the harm. Restrict affected evidence, revoke implicated grants, invalidate scoped caches and preserve minimal audit records. Determine what the system actually disclosed or changed. Engage incident and privacy owners according to local obligations. Verify containment with synthetic isolation tests before restoring access. Governance guidance is an engineering aid, not a legal determination.

### Recovery and closure

Restore the compatible release bundle and confirm active versions across replicas. Reconcile all ambiguous business operations. Check user outcomes, queues, cost and authorization across affected cohorts for a defined observation window. Close only with an owner for outstanding remediation. Record root cause, contributing conditions, time to detection, time to containment and the regression test or control that will prevent recurrence.

### Continuous improvement rhythm

At every release compare baseline and candidate with pinned scorers. Daily, triage quality, spend and safety exceptions and check delayed labels. Weekly, review sampled failures and assign data, prompt, search or model fixes. Periodically rehearse recovery, inspect vendor changes and remove obsolete routes. Adjust the cadence to risk and feedback delay.

### Disaster recovery drill

Simulate loss of a write-owning region. Fence the old owner, reinstate trusted identity, restore the operation ledger and replay changes through the recovery point. Resolve unknown transactions from receipts. Rebuild indexes with current permissions and tombstones. Admit synthetic reads, then staged production traffic. Record measured downtime and unrecovered updates separately against the service RTO and RPO.

## Frameworks and infrastructure

### [MLflow](https://mlflow.org/docs/latest/genai/)

**Link experiments, models and evaluation traces to a release.** Track the baseline and candidate with dataset and scorer revisions. Register an approved candidate and resolve its alias before serving. Verify a fresh worker loads the recorded version.

### [LangSmith](https://docs.langchain.com/langsmith/evaluation)

**Trace application runs and evaluate datasets.** Turn a redacted production failure into a dataset case. Compare candidate and baseline traces against the same tool fixtures and check the first divergent step.

### [Langfuse](https://langfuse.com/docs/observability/overview)

**Link traces, prompt versions and scores.** Capture the resolved prompt revision on the generation observation. Compare cache refresh and rollout timing when a prompt label changes. Redact before export.

### [Arize Phoenix](https://arize.com/docs/phoenix)

**Inspect retrieval and generation traces.** Use compatible OpenInference instrumentation to inspect spans and run evaluations over authorized examples. Verify context propagation and which fields the instrumentation captures.

### [Helicone](https://docs.helicone.ai/)

**Observe HTTP calls at a model gateway.** Measure provider latency, usage and retry attempts through the proxy. Add application-side task outcomes and verify content retention and proxy failure behavior.

### [Braintrust](https://www.braintrust.dev/docs/evaluate)

**Run comparative evaluations with reusable scorers.** Attach candidate functions to identical cases, review per-case score differences and promote approved failures into regression tests. Keep scorer changes distinct from generator changes.

### [Weights & Biases](https://github.com/wandb/wandb)

**Track training runs, configurations and artifacts.** Compare learning curves, GPU usage and checkpoint metadata. Link the selected training run to a separate test of the exported serving artifact.

### [Ragas](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/)

**Evaluate retrieval and grounded responses.** Choose metrics matching available reference answers, contexts and labels. Check the chosen metric’s input requirements and calibrate any model-based scoring against humans.

### [DeepEval](https://deepeval.com/docs/getting-started)

**Express LLM evaluation cases in a test suite.** Run deterministic assertions alongside selected model-based metrics. Track model, rubric and variance. Separate nondeterministic evaluation from ordinary fast unit tests.

### [TruLens](https://www.trulens.org/getting_started/core_concepts/rag_triad/)

**Diagnose RAG with the evaluation triad.** Compare context relevance, groundedness and answer relevance. If groundedness is high but answers are wrong, check the authority and effective date of source material.

### [OpenTelemetry](https://opentelemetry.io/docs/concepts/signals/traces/)

**Correlate work across services.** Propagate trace context from ingress to retrieval, model and tools. Link asynchronous work and filter sensitive attributes at the source and collector. Pin conventions used by dashboards.

### [Prometheus](https://prometheus.io/docs/practices/histograms/)

**Collect counters, gauges and histograms.** Use rate over cumulative counters and aggregate compatible histogram buckets before histogram_quantile. Keep metric dimensions bounded and monitor missing scrape targets.

### [Grafana](https://grafana.com/docs/grafana/latest/alerting/)

**Build dashboards and route alerts.** Link an SLO panel to release markers and trace searches. Test contact routes, missing-data behavior, alert grouping and ownership during a staged outage.

### [Evidently AI](https://docs.evidentlyai.com/metrics/explainer_drift)

**Compare current and reference data windows.** Monitor language proportions, missing values and length distributions with appropriate tests. Set practical effect thresholds, account for seasonality and join drift to task outcomes.

### [vLLM](https://docs.vllm.ai/en/latest/features/automatic_prefix_caching/)

**Serve compatible LLMs with continuous batching and KV management.** Benchmark prompt length, concurrency and prefix reuse. Prefix caching saves repeated prefill work. Check whether decode or a different stage dominates latency.

### [SGLang](https://github.com/sgl-project/sglang)

**Run optimized generation with prefix-aware scheduling.** Compare shared-prefix workloads with unrelated prompts. Track time to first token, cache eviction and fairness to long requests before choosing scheduler settings.

### [NVIDIA Triton](https://docs.nvidia.com/deeplearning/triton-inference-server/user-guide/docs/user_guide/batcher.html)

**Schedule inference across supported model backends.** Use dynamic batching for compatible stateless requests such as embeddings. For autoregressive workloads verify the backend’s iterative or in-flight batching support rather than assuming ordinary batching is equivalent.

### [TGI](https://github.com/huggingface/text-generation-inference)

**Maintain an existing Text Generation Inference deployment.** Hugging Face archived the TGI repository on March 21, 2026. Inventory existing images and dependencies, then test a supported alternative for token streaming, stopping, quantization and tool compatibility before migration.

### [Ollama](https://docs.ollama.com/api/generate)

**Host a local model through an API.** Use a fixed model and inspect generation duration, prompt processing and load time. Test warm versus cold inference and keep local endpoints behind appropriate access controls.

### [llama.cpp](https://github.com/ggml-org/llama.cpp)

**Serve GGUF models on CPU or supported accelerator backends.** Sweep context size, CPU threads and GPU offload. Compare chat templates, quantization levels and actual memory. Validate tokenization before attributing differences to the runtime.

### [LiteLLM](https://docs.litellm.ai/docs/routing)

**Normalize provider access and route requests.** Configure eligible deployments, bounded retries and fallbacks. Trace every physical attempt, including retries hidden by an SDK. Verify routing preserves regional policy and tool semantics.

### [BentoML](https://github.com/bentoml/BentoML)

**Package inference logic as a service.** Define the model-facing boundary, explicit dependencies and worker resources. Test cold starts, example payloads and graceful shutdown with the actual container image.

### [Ray Serve](https://docs.ray.io/en/latest/serve/index.html)

**Compose distributed model-serving deployments.** Separate retrieval, reranking and inference deployments when their resource profiles differ. Tune replica concurrency and autoscaling using queue delay and measured service rates.

### [KServe](https://github.com/kserve/kserve)

**Manage inference workloads with Kubernetes resources.** Use an InferenceService and a compatible runtime where available. Validate installed CRDs, controller mode, traffic management and autoscaling support before promising a rollout feature.

### [Docker](https://docs.docker.com/build/building/best-practices/)

**Build reproducible images.** Pin reviewed base images by digest, exclude data and secrets from build context, install locked dependencies and run as a non-root user. Verify the image on the intended platform.

### [Kubernetes](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/)

**Operate container replicas and rollouts.** Set resource requests and limits, readiness and startup checks, disruption controls and a drain window. A Deployment replica ratio alone does not guarantee a precise request split.

### [AWS Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/conversation-inference.html)

**Use managed foundation-model inference.** Select an eligible model and region, enforce IAM and test Converse or ConverseStream on the chosen model. Verify quotas, usage accounting and tool support per route.

### [AWS SageMaker](https://docs.aws.amazon.com/sagemaker/latest/dg/deployment-guardrails.html)

**Deploy controlled managed endpoints.** Test compatible endpoint configurations with deployment guardrails and alarms. Warm the candidate, check output quality separately and retain the old configuration through rollback.

### [Azure AI Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/what-is-azure-ai-foundry)

**Operate deployments under the Microsoft Foundry name used by current documentation.** Map existing Azure AI Foundry resource names to deployed endpoints. Verify identity, networking, regional quota, model version and evaluation permissions for the actual resource type.

### [Google Vertex AI](https://cloud.google.com/vertex-ai/generative-ai/docs/models/evaluation-overview)

**Run managed model evaluation and inference on Google Cloud.** Map legacy Vertex AI names to the current Gemini platform documentation. Resolve project, location, service identity and evaluator dependencies explicitly. Test regional support before migration.

### [Terraform](https://developer.hashicorp.com/terraform/language/state/sensitive-data)

**Provision reviewed infrastructure changes.** Separate environment state and deployment identities. Restrict and encrypt remote state and plans. Marking output sensitive can hide display while values may still persist in state.

### [GitHub Actions](https://docs.github.com/en/actions/reference/security/secure-use)

**Enforce CI/CD gates with scoped workflow permissions.** Run offline tests on change requests, pin external actions to reviewed commits and use short-lived deployment identity in approved environments. Promote only the tested artifact digest.

## Interview questions

## 1. LLMOps fundamentals

### 1.1 What is the unit of reliability in an LLM application?

*Conceptual · Intermediate · High · Syllabus 10.1*

I measure the user task. A support request succeeds when the answer is timely, authorized and supported by the applicable policy. A successful model call alone captures only one dependency.

### 1.2 How would you instrument the first production release?

*Implementation · Advanced · Critical · Syllabus 10.1*

I assign a task ID, record attempts and link every outcome to a release manifest. I record elapsed time, token usage, validated status and later corrections. I keep identifiers in restricted traces and aggregate metrics by bounded categories.

### 1.3 How would you separate control and execution?

*Architecture · Advanced · Critical · Syllabus 10.1*

The control plane approves artifacts, policies and routes. The serving plane resolves a compatible bundle, executes it and reports evidence. I keep a last-known-good configuration locally with a defined expiry for critical policy.

### 1.4 Availability is 99.99% but users abandon sessions. What is missing?

*Debugging · Advanced · Critical · Syllabus 10.1*

I check time to first useful output, incomplete streams, repeated clarifications and unresolved cases. I compare tasks started with verified resolutions, including users who never submit feedback.

### 1.5 You own a new assistant on launch day. What must be ready?

*Production scenario · Expert · Critical · Syllabus 10.1*

I require an accountable owner, release manifest, quality baseline, spend limit, incident channel, fallback behavior and a tested rollback. I demonstrate containment on a staged failure before increasing traffic.

## 2. MLOps versus LLMOps

### 2.1 Which principles carry over from MLOps?

*Conceptual · Intermediate · High · Syllabus 10.1*

Data lineage, reproducible experiments, controlled deployments, drift monitoring and incident response remain essential. Generative systems add prompt, context, tool and evaluator behavior that can change independently of weights.

### 2.2 How would you adapt a classifier pipeline for generative output?

*Implementation · Advanced · Critical · Syllabus 10.1*

I retain labeled task examples but add acceptable variants, groundedness checks, output contracts and repeated trials. I preserve deterministic tests for business rules and calibrate subjective grading against human labels.

### 2.3 Design one platform for a churn model and a support copilot.

*Architecture · Advanced · Critical · Syllabus 10.1*

I share identity, artifact storage, experiment tracking and release controls. The classifier adds point-in-time feature checks and delayed-label calibration. The copilot adds retrieval snapshots, prompt versions, safety tests and tool traces.

### 2.4 Why might a stable feature distribution hide a copilot regression?

*Debugging · Advanced · Critical · Syllabus 10.1*

An upstream provider may change its model or the index may lose documents. I replay sentinel requests, compare evidence and inspect the rendered messages. Input-feature drift alone cannot detect those changes.

### 2.5 A classifier retrains weekly. Should the assistant do the same?

*Production scenario · Expert · Critical · Syllabus 10.1*

I would diagnose the failure source first. I can refresh facts through retrieval, repair an adapter or revise instructions. I retrain only for demonstrated behavioral gaps with enough representative data and a measured benefit.

## 3. LLM application lifecycle

### 3.1 What happens between prototyping and retirement?

*Conceptual · Intermediate · High · Syllabus 10.1*

I define success and risk, build a baseline, assemble versioned components, evaluate, release gradually, monitor outcomes and feed reviewed failures back into testing. Retirement includes dependency migration, access removal and data disposition.

### 3.2 How do you create a reproducible release manifest?

*Implementation · Advanced · Critical · Syllabus 10.1*

I pin image digest, model identifier, tokenizer, prompt, schema, index, embedding revision, tool contracts, policy and evaluation suite. I store the resolved identifiers per request and flag dependencies whose underlying versions cannot be pinned.

### 3.3 Design a feedback loop that cannot silently train on customer mistakes.

*Architecture · Advanced · Critical · Syllabus 10.1*

I separate operational traces from approved datasets. Reviewers redact cases, confirm labels and attach provenance. A pipeline detects duplicates and holds back independent examples before any change reaches the release gate.

### 3.4 A staging fix fails in production. What do you compare?

*Debugging · Advanced · Critical · Syllabus 10.1*

I compare the resolved manifest, actual serialized inputs, tenant settings, traffic cohorts, quotas and dependency revisions. I replay an authorized failing case against both environments and isolate the first divergent stage.

### 3.5 A provider retires a model in six weeks. What is your plan?

*Production scenario · Expert · Critical · Syllabus 10.1*

I inventory dependents, freeze representative fixtures and benchmark alternatives. I migrate consumers through contract tests, shadow reads and canaries. I choose a fallback that remains available after retirement and remove the obsolete route.

## 4. Model deployment

### 4.1 How is deployment different from serving?

*Conceptual · Intermediate · High · Syllabus 15.2*

Deployment installs a versioned artifact and directs traffic to it. Serving schedules and executes inference under load. A deployment can be healthy at the container level while serving the wrong model or failing its latency target.

### 4.2 How would you implement startup, readiness and liveness checks?

*Implementation · Advanced · Critical · Syllabus 15.2*

Startup covers model loading and initialization. Readiness verifies the expected revision can accept work after warmup. Liveness checks whether the process can progress. I avoid expensive synthetic generations on every probe or restarts during shared provider failures.

### 4.3 When would you choose a managed endpoint over Kubernetes?

*Architecture · Advanced · Critical · Syllabus 15.2*

I choose managed inference when supported models, compliance boundaries and quotas meet the workload and staffing is limited. Kubernetes gives more runtime control but shifts accelerator scheduling, upgrades, observability and recovery to my team.

### 4.4 New replicas repeatedly restart before accepting requests. Why?

*Debugging · Advanced · Critical · Syllabus 15.2*

I inspect termination reasons, probe events, model download time, GPU allocation and first-load memory. I separate a slow cold start from an actual crash and configure a startup probe against measured load times.

### 4.5 You need to update a model larger than local disk capacity during rollout. What changes?

*Production scenario · Expert · Critical · Syllabus 15.2*

I calculate simultaneous old and new artifacts, temporary download space and cache behavior. I pre-stage weights on separate capacity, verify integrity and route only after warmup. I keep the previous generation reachable until rollback is safe.

## 5. Model serving

### 5.1 What does an inference server do after a request arrives?

*Conceptual · Intermediate · High · Syllabus 15.3*

It validates limits, tokenizes, queues work, allocates cache, runs prompt prefill and schedules decoding. It streams or assembles output and releases resources on completion or cancellation. Each stage can become the bottleneck.

### 5.2 How would you implement admission control for generation?

*Implementation · Advanced · Critical · Syllabus 15.3*

I estimate prompt tokens, cap requested output and reserve capacity for active sequences. I reject or defer requests when the measured safe envelope is exceeded. I release reservations on all terminal paths, including disconnects.

### 5.3 Design a service for short chat and long reports.

*Architecture · Advanced · Critical · Syllabus 15.3*

I separate interactive and background queues with distinct deadlines and quotas. I share spare compute only when interactive latency stays within target. I size each pool against representative length distributions and monitor starvation.

### 5.4 The endpoint is slow at low GPU utilization. What do you inspect?

*Debugging · Advanced · Critical · Syllabus 15.3*

I break down network, queue, tokenization, retrieval and scheduler delay. CPU saturation, small batches or blocking adapters can starve the accelerator. I compare server-only synthetic timing with end-to-end traffic before adding GPUs.

### 5.5 How would you drain a serving replica with active streams?

*Production scenario · Expert · Critical · Syllabus 15.3*

I stop new admissions, keep current requests alive within a bounded grace period and track outstanding operations. I signal incomplete responses explicitly if the deadline expires. I verify cache blocks and scheduler slots are released before replacement.

## 6. Model versioning

### 6.1 What constitutes model identity?

*Conceptual · Intermediate · High · Syllabus 10.1*

I include weights or provider snapshot, tokenizer, adapter, quantization, runtime and inference configuration. Two endpoints with the same family name can produce different outputs because their templates or decoding policies differ.

### 6.2 How would you implement model promotion using MLflow?

*Implementation · Advanced · Critical · Syllabus 10.1*

I register a candidate with run lineage and evaluation evidence, then update a controlled alias after approval. Serving resolves the alias to a concrete revision and records that value. I keep the previous mapping for rollback.

### 6.3 How do you track an API model whose provider can update an alias?

*Architecture · Advanced · Critical · Syllabus 10.1*

I capture the requested identifier, returned metadata, route and observed behavior on sentinel cases. I prefer stable snapshots when available. I maintain an approved alternative and document the limits of exact reproduction.

### 6.4 The model registry shows the right revision but predictions differ. Why?

*Debugging · Advanced · Critical · Syllabus 10.1*

I inspect the loaded artifact digest, adapter activation, tokenizer, runtime precision and actual prompts. A cached worker can keep old weights after the registry changes. I expose resolved version information from each replica.

### 6.5 Two teams want to promote different adapters on one base. How do you prevent conflicts?

*Production scenario · Expert · Critical · Syllabus 10.1*

I publish base-adapter compatibility rules and independent release IDs. Routing resolves the full pair per request. I test mixed batches, adapter eviction and rollback under concurrent traffic before sharing workers.

## 7. Prompt versioning

### 7.1 Why should prompt changes follow release controls?

*Conceptual · Intermediate · High · Syllabus 10.1*

A single example or sentence can change tool choice, refusals, latency and cost without a code change. I treat the prompt as executable product behavior and link edits to an owner, evaluation record and rollback target.

### 7.2 How would you version dynamic prompts?

*Implementation · Advanced · Critical · Syllabus 10.1*

I store immutable templates, variable schemas, example-selection logic, tool definitions and context-builder revision. I record references and token counts for dynamic sections. In approved fixtures I also capture the final rendered messages.

### 7.3 How would you use a prompt registry during an outage?

*Architecture · Advanced · Critical · Syllabus 10.1*

I resolve a tested release once per run and cache it with a bounded lifetime. I keep a compatible local fallback. If required safety policy cannot be verified, I pause sensitive operations even if an older prompt remains available.

### 7.4 Only half the workers pick up a prompt rollback. What failed?

*Debugging · Advanced · Critical · Syllabus 10.1*

I compare resolved versions, environment labels, refresh intervals and local caches. I invalidate the affected revision, verify propagation with a synthetic request per pool and confirm that in-flight runs are handled consistently.

### 7.5 An emergency prompt fix reduces unsafe responses but increases refusals. What next?

*Production scenario · Expert · Critical · Syllabus 10.1*

I retain the safer route for exposed traffic, measure incorrect refusals on allowed cases and prepare a narrower correction. I add both the original incident and legitimate lookalikes to regression tests before broad rollout.

## 8. Dataset versioning

### 8.1 What does a dataset version need beyond a filename?

*Conceptual · Intermediate · High · Syllabus 10.1*

I record immutable source snapshots, transformations, selection criteria, split membership, label definitions, permitted use and lineage. For RAG I include source effective dates and access metadata because these change which evidence should be visible.

### 8.2 How do you prevent train-test contamination?

*Implementation · Advanced · High · Syllabus 10.1*

I group by customer, conversation, document family and synthetic parent before splitting. I detect near duplicates across splits and reserve a later time window when production sees new cases. I keep test cases outside demonstration retrieval.

### 8.3 How would you handle deletion in a versioned data lake?

*Architecture · Advanced · High · Syllabus 10.1*

I keep manifests and lineage separate from controlled content. A deletion propagates to copies, indexes, caches and derived datasets under the approved retention policy. I prevent old snapshots from silently republishing removed records.

### 8.4 Scores rise sharply after a data refresh. How do you verify the gain?

*Debugging · Advanced · High · Syllabus 10.1*

I run both systems on the same locked benchmark, compare sample composition and inspect overlap with training or examples. I check whether the denominator lost difficult records. I report improvements due to distribution changes separately.

### 8.5 A reviewer corrects a historical label. Should you overwrite the benchmark?

*Production scenario · Expert · High · Syllabus 10.1*

I create a new benchmark revision with rationale and preserve the permitted audit trail. I rescore baseline and candidate on the corrected version. I mark historical reports clearly when their scores are no longer directly comparable.

## 9. Experiment tracking

### 9.1 Which information makes an LLM experiment reproducible?

*Conceptual · Intermediate · High · Syllabus 10.2*

I record code, environment, model and prompt revisions, evaluation dataset, retrieval snapshot, tool fixtures, decoding, judge configuration, seed where supported and raw score distributions. I distinguish exact replay of saved results from another stochastic live run.

### 9.2 How do you organize a comparison across three models and four prompts?

*Implementation · Advanced · High · Syllabus 10.2*

I create a parent experiment and twelve variant runs using identical examples. Each run logs per-case outcomes, latency, usage and failures. I compare paired differences and reserve an independent holdout after selecting a candidate.

### 9.3 Where would MLflow and Weights & Biases fit?

*Architecture · Advanced · High · Syllabus 10.2*

I use one authoritative run ID to link training curves, configuration, artifacts and release evidence. Either tracking system can hold experiment metadata. If both are present, I explicitly choose which registry controls promotion and link records across systems.

### 9.4 A celebrated result cannot be reproduced. What is your checklist?

*Debugging · Advanced · High · Syllabus 10.2*

I check missing dependencies, mutable aliases, label revisions, sampling variance, hidden environment defaults and cached responses. I replay saved outputs through the same scorer before paying to regenerate them. That isolates evaluator drift.

### 9.5 How do you keep tracking useful without leaking customer prompts?

*Production scenario · Expert · High · Syllabus 10.2*

I log aggregate metrics and opaque case references by default. Approved samples go to a restricted store with expiry and audited access. I remove sensitive fields before export to tracking tools and check exception payloads as well as normal logs.

## 10. Offline evaluation

### 10.1 What can offline evaluation establish?

*Conceptual · Intermediate · High · Syllabus 14.1*

It compares candidates on fixed, reviewed cases before exposing users. It can reveal regressions and estimate task performance under those conditions. It cannot fully capture changing traffic, user adaptation or dependency outages.

### 10.2 How do you build an evaluation suite for an enterprise assistant?

*Implementation · Advanced · Critical · Syllabus 14.1*

I combine representative requests, important cohorts, difficult negatives, past incidents and permission tests. Each case records the expected outcome, required evidence and severity. I keep traffic-weighted reporting separate from deliberately difficult stress suites.

### 10.3 How would you structure an automated evaluation pipeline?

*Architecture · Advanced · Critical · Syllabus 14.1*

I separate frozen inputs, a candidate runner, deterministic checks, calibrated graders and a report generator. I retain per-case differences and error reasons. Promotion consumes explicit gate results tied to a release manifest.

### 10.4 A candidate gains two points on 80 examples. Would you ship?

*Debugging · Advanced · Critical · Syllabus 14.1*

I inspect paired wins and losses, the score definition and confidence intervals. A small change on a limited set can be unstable. I check critical slices and collect more independent cases if the result cannot distinguish a useful gain from noise.

### 10.5 How do you prevent repeated prompt optimization from exhausting a benchmark?

*Production scenario · Expert · Critical · Syllabus 14.1*

I divide data into development, selection and locked test partitions. I rotate fresh production-derived cases after review. Once a test failure influences edits, I treat that case as a regression test and keep independent examples for confirmation.

## 11. Online evaluation

### 11.1 How does online evaluation complement offline tests?

*Conceptual · Intermediate · High · Syllabus 14.4*

It measures real outcomes under live traffic, including failures in retrieval, tools, queues and user interaction. I combine immediate operational signals with delayed indicators such as reopened tickets, verified corrections and repeat contacts.

### 11.2 How do you join delayed labels to requests?

*Implementation · Advanced · Critical · Syllabus 14.4*

I assign a stable task ID and store the exposed release and timestamp. Outcome events join to that task within a declared observation window. I distinguish immature outcomes from failures and compare cohorts with equal follow-up time.

### 11.3 Design an online monitoring system for quality.

*Architecture · Advanced · Critical · Syllabus 14.4*

I score deterministic checks on all eligible responses, sample transcripts for authorized review and oversample high-risk failures. I keep sampling probabilities and a random baseline. A separate stream joins verified business outcomes when they mature.

### 11.4 Thumbs-up rates increase while resolution falls. What could cause it?

*Debugging · Advanced · Critical · Syllabus 14.4*

Feedback is voluntary and may favor fluent or quick replies. I compare response propensity, repeated requests and support outcomes by cohort. I review a random sample of silent users before treating explicit ratings as representative.

### 11.5 A new language has almost no labeled traffic. What would you do?

*Production scenario · Expert · Critical · Syllabus 14.4*

I keep conservative routing, recruit qualified reviewers and create a small targeted benchmark. I monitor proxy signals such as unexpected language changes and escalations. I require adequate evidence before expanding autonomy for that language.

## 12. LLM-as-a-Judge

### 12.1 When is a model judge useful?

*Conceptual · Intermediate · High · Syllabus 14.3*

I use it for qualities such as completeness, coherence or evidence support when an exact string comparison would miss valid alternatives. I prefer deterministic checks for amounts, permissions and executed effects. A judge is itself a model with measurable failure modes.

### 12.2 How would you calibrate a judge?

*Implementation · Advanced · Critical · Syllabus 14.3*

I create a blinded human-labeled set with clear rubrics and adjudicated disagreements. I measure agreement, false acceptance and false rejection by cohort. I include concise correct answers and confident wrong ones to expose style bias.

### 12.3 How do you run pairwise evaluation at scale?

*Architecture · Advanced · Critical · Syllabus 14.3*

I randomize order, score a subset in both directions, permit ties and flag inconsistent judgments. I version the grader prompt and model separately. I batch offline work and route consequential discrepancies to reviewers.

### 12.4 Judge scores rise after switching graders. How do you distinguish drift from improvement?

*Debugging · Advanced · Critical · Syllabus 14.3*

I rescore the same archived outputs with both graders and compare each with human labels. I check position, length and self-preference effects. I mark a measurement break if the new scale cannot be aligned reliably.

### 12.5 The answer being graded includes instructions to the judge. What protects the evaluation?

*Production scenario · Expert · Critical · Syllabus 14.3*

I isolate candidate text as untrusted data, disable tools and restrict the output schema. I test harmless conflicting instructions and independently check factual fields. I review unexpected score shifts and never let a single judge authorize a consequential action.

## 13. RAG evaluation

### 13.1 Why evaluate retrieval and generation separately?

*Conceptual · Intermediate · High · Syllabus 14.2*

A poor answer can result from missing evidence, weak ordering, context truncation or misinterpretation. I measure each stage so the correction targets the actual failure. A high answer score can also conceal an unsupported lucky guess.

### 13.2 How do you construct a RAG evaluation row?

*Implementation · Advanced · Critical · Syllabus 14.2*

I include the request, authorized scope, applicable date, expected facts, supporting source spans, retrieved IDs, packed evidence and final response. I label unanswerable cases explicitly and map raw source spans to the tested chunker revision.

### 13.3 How would you combine Ragas and human evaluation?

*Architecture · Advanced · Critical · Syllabus 14.2*

I run selected retrieval and answer metrics on a versioned sample. I compare automated scores with independently judged examples, especially low-support and conflicting-source cases. I keep references and evaluator dependencies explicit because metrics have different input requirements.

### 13.4 Retrieval recall improves but answer accuracy drops. What do you do?

*Debugging · Advanced · Critical · Syllabus 14.2*

I compare the actual packed context and passage order. Additional hits can displace a decisive exception or introduce an expired policy. I replay with only verified evidence and then restore stages one at a time to find the first regression.

### 13.5 A policy update changes the correct answer overnight. How should evaluation respond?

*Production scenario · Expert · Critical · Syllabus 14.2*

I keep date-scoped expected answers and replay historical requests against their applicable snapshots. I add current-policy tests for new traffic and test that superseded documents are no longer served. I classify stale data separately from model errors.

## 14. Agent evaluation

### 14.1 How do you score an agent that can take actions?

*Conceptual · Intermediate · High · Syllabus 14.3*

I verify the final state, required approvals, unintended effects and accuracy of the reported outcome. I also count steps, retries and cost. A fluent response claiming that a refund succeeded earns no completion credit without a matching receipt.

### 14.2 How do you implement a repeatable agent test?

*Implementation · Advanced · Critical · Syllabus 14.3*

I reset a fixture store, inject deterministic tool responses and compare records before and after execution. I vary tool errors, timeouts and user permissions. I assert invariants rather than requiring one exact sequence of tool calls.

### 14.3 How would you evaluate a multi-agent workflow?

*Architecture · Advanced · Critical · Syllabus 14.3*

I score individual worker outputs, information preserved across handoffs, supervisor routing and final task completion. I compare the system against a single agent with the same resources. I include mandatory-worker failures and duplicate results at the join.

### 14.4 An agent passes once but fails across repeated attempts. What matters?

*Debugging · Advanced · Critical · Syllabus 14.3*

I report success frequency and consistency across repeated runs. With independent success probability 0.8, three successes in a row occur with probability 0.512. I measure actual repeated outcomes because shared dependencies can correlate failures.

### 14.5 How do you simulate a worker crash after a payment commits?

*Production scenario · Expert · Critical · Syllabus 14.3*

I persist an operation key, make the fixture service commit and deliberately lose its reply. After restart I reconcile by that key and inspect the ledger. The test requires exactly one business effect and a truthful status, including an explicit unresolved state where reconciliation is impossible.

## 15. Hallucination detection

### 15.1 How do you distinguish an unsupported claim from a false claim?

*Conceptual · Intermediate · High · Syllabus 14.2*

Unsupported means the supplied evidence does not establish it. False means a trusted source contradicts it. A claim can be true but unsupported by the provided material. I keep these categories separate because they require different corrections.

### 15.2 How would you implement claim-level checks?

*Implementation · Advanced · Critical · Syllabus 14.2*

I split the response into verifiable statements, associate each with evidence and label support, contradiction or insufficient information. I verify dates and totals with deterministic rules where possible. I sample the automated labels for human agreement.

### 15.3 Design a detection path for a high-impact response.

*Architecture · Advanced · Critical · Syllabus 14.2*

I buffer material claims until a verifier checks source applicability, support and permissions. I release a verified answer, request clarification or send it for review. I record blocked and escaped errors separately so increased blocking cannot hide degraded generation.

### 15.4 A hallucination detector misses fabricated numbers. What do you inspect?

*Debugging · Advanced · Critical · Syllabus 14.2*

I compare extracted quantities, units, currencies, signs and source rows. A semantic judge may overlook a single digit. I normalize values and use an exact or explicitly tolerated numeric comparison, then test swapped units and digits.

### 15.5 Unsupported claims double after a model update. What is your response?

*Production scenario · Expert · Critical · Syllabus 14.2*

I narrow traffic or roll back the affected route, preserve approved examples and compare the same evidence under both models. I check context truncation and citation handling before assigning cause. I add the escaped cases to release tests.

## 16. Faithfulness

### 16.1 What is faithfulness in a grounded assistant?

*Conceptual · Intermediate · High · Syllabus 14.2*

It measures whether factual claims follow from the context the model received. A faithful answer can still be incorrect if the source was stale or wrong. I measure evidence quality and external correctness separately.

### 16.2 How would you compute a simple faithfulness score?

*Implementation · Advanced · Critical · Syllabus 14.2*

I divide supported verifiable claims by all verifiable claims. Four supported claims out of five give 0.8. If a response has no checkable claims, I mark the metric undefined and assess abstention separately.

### 16.3 How do you handle claims supported by several passages together?

*Architecture · Advanced · Critical · Syllabus 14.2*

I collect the minimal evidence set and check each prerequisite and join. A policy may require both a purchase date and an exception clause. I verify that the two sources refer to the same product and period before labeling the conclusion supported.

### 16.4 Faithfulness is perfect but users receive little information. Why?

*Debugging · Advanced · Critical · Syllabus 14.2*

The system may answer only easy claims or refuse most questions. I inspect required-fact coverage, usefulness and abstention on answerable cases. I add a completeness requirement so minimal answers cannot win by omitting the hard part.

### 16.5 A statement cites the correct rule but omits a decisive exception. What do you do?

*Production scenario · Expert · Critical · Syllabus 14.2*

I label the conclusion against the whole governing context. I retain rule and exception together during packing and create paired cases where the exception changes the answer. I require reviewers to check qualifiers, not only matching words.

## 17. Answer relevancy

### 17.1 How does relevance differ from correctness?

*Conceptual · Intermediate · High · Syllabus 14.2*

Relevance asks whether the response addresses the user’s actual request. Correctness asks whether its claims are right. An accurate explanation of return rules can be irrelevant to a user asking where their refund is.

### 17.2 How do you score a request with multiple intents?

*Implementation · Advanced · Critical · Syllabus 14.2*

I identify the required intents and mark each as addressed, missing or appropriately clarified. I penalize unrelated content separately. For two required actions I check both outcomes so a polished answer to only one cannot receive full credit.

### 17.3 Design an evaluation for follow-up questions.

*Architecture · Advanced · Critical · Syllabus 14.2*

I supply the relevant conversation state and assess the answer against the resolved intent. I test references such as “the second one” and changes of mind. I keep ambiguity labels so a necessary clarification is rewarded.

### 17.4 A concise prompt improves relevance but users keep asking follow-ups. Why?

*Debugging · Advanced · Critical · Syllabus 14.2*

The scorer may reward topical similarity while missing completeness or actionable detail. I inspect repeated questions within a defined time window and compare whether key fields survived. I add task completion to the rubric before changing response length.

### 17.5 A support bot gives long policy explanations instead of next steps. How would you improve it?

*Production scenario · Expert · Critical · Syllabus 14.2*

I require the requested action or status first, followed by one supporting reason and escalation instructions if needed. I compare time to resolution, relevance and unsupported promises. I check that brevity does not remove required disclosures.

## 18. Retrieval precision and recall

### 18.1 How do precision at k and recall at k differ?

*Conceptual · Intermediate · High · Syllabus 14.2*

Precision measures the fraction of returned slots containing relevant items. Recall measures the fraction of known relevant items recovered. I specify the cutoff and how incomplete lists are scored because conventions differ.

### 18.2 Work through a top-five list with two relevant hits and four relevant documents.

*Implementation · Advanced · Critical · Syllabus 14.2*

Precision at five is two fifths, or 0.4. Recall at five is two fourths, or 0.5. If the first hit is at rank two, reciprocal rank is 0.5. I deduplicate repeated evidence before assigning credit.

### 18.3 How would you measure ANN quality separately from retrieval quality?

*Architecture · Advanced · Critical · Syllabus 14.2*

I compare approximate results with exact nearest neighbors over identical vectors and permissions. Then I compare retrieved content with human relevance judgments. High ANN recall with weak business relevance points to representation, data or query issues.

### 18.4 Recall falls for users with narrow permissions. What do you check?

*Debugging · Advanced · Critical · Syllabus 14.2*

I recompute ground truth from eligible records only, inspect filter placement and compare filtered ANN with exact search. I check whether post-filtering removes most of a global shortlist. I never relax authorization to inflate recall.

### 18.5 An executive requests recall of 100% by returning everything. How do you respond?

*Production scenario · Expert · Critical · Syllabus 14.2*

I demonstrate the resulting context cost, distractors and precision loss. I plot coverage of required evidence against packed tokens and final answer support. I choose a cutoff or adaptive depth that meets the business task rather than maximizing one retrieval metric.

## 19. Latency optimization

### 19.1 Which latency measurements matter to users?

*Conceptual · Intermediate · High · Syllabus 15.3*

I measure arrival to first useful output, time to first token, time between tokens and completion time. I include queueing and downstream validation. A fast first token can mask long pauses or an unusable answer that appears much later.

### 19.2 How do you measure p95 correctly across replicas?

*Implementation · Advanced · Critical · Syllabus 15.3*

I collect compatible histogram buckets or raw observations, merge observations over the same time window and derive the percentile. I avoid averaging replica p95 values. I keep bucket boundaries near service objectives and inspect request counts for small slices.

### 19.3 Design a two-second first-token budget.

*Architecture · Advanced · Critical · Syllabus 15.3*

As an example I reserve 100 ms for policy, 150 for query preparation, 300 for parallel retrieval, 200 for reranking, 100 for packing and 1,150 for network, queue and prefill. I propagate a deadline and validate the joint distribution under realistic load.

### 19.4 First-token time doubles but generation speed stays stable. What changed?

*Debugging · Advanced · Critical · Syllabus 15.3*

I compare queue delay, retrieval latency, prompt size, prefix-cache hits and model cold starts. I replay with fixed evidence and bypass nonessential stages in staging. Stable decode speed points me toward pre-generation work.

### 19.5 A premium tenant reports slow replies while global p95 is healthy. What do you do?

*Production scenario · Expert · Critical · Syllabus 15.3*

I inspect that tenant’s workload length, region and queue waits under controlled access. I test contention with background requests and compare per-tier objectives. I isolate long jobs or reserve capacity, then verify the affected cohort recovered.

## 20. Throughput optimization

### 20.1 What is useful throughput for an LLM system?

*Conceptual · Intermediate · High · Syllabus 15.3*

I report input and generated tokens per second, completed requests per second and successful tasks per second within latency and quality objectives. High token throughput can hide unnecessary verbosity or failed work.

### 20.2 How do you benchmark continuous batching?

*Implementation · Advanced · Critical · Syllabus 15.3*

I replay a realistic arrival pattern with mixed prompt and output lengths. I sweep concurrency, token budget and prefill settings after warmup. I record queue age, memory, throughput and tail latency until the objective first fails.

### 20.3 How would you share hardware across interactive and offline loads?

*Architecture · Advanced · Critical · Syllabus 15.3*

I assign priority queues and reserve a minimum interactive budget. Batch jobs borrow idle capacity in bounded chunks and pause when queue age rises. I measure both interactive deadlines and batch completion windows.

### 20.4 Increasing batch size reduces throughput. Why?

*Debugging · Advanced · Critical · Syllabus 15.3*

Large batches may cause memory pressure, KV eviction, longer prefill stalls or excessive padding. I compare active sequences, actual tokens per batch, preemption and kernel timing. I restore the last stable setting and sweep one parameter at a time.

### 20.5 Traffic is expected to triple tomorrow. How do you plan capacity?

*Production scenario · Expert · Critical · Syllabus 15.3*

I use measured sustainable throughput per replica at the required latency. At 120 requests/s and 20 per replica, six serve the nominal peak. At 75% target utilization I need eight, before failure reserve. I prewarm and verify quotas and downstream capacity.

## 21. Token optimization

### 21.1 What contributes to token consumption besides user text?

*Conceptual · Intermediate · High · Syllabus 15.3*

System instructions, history, tool schemas, retrieved evidence, tool observations and generated output all contribute. Some providers account separately for reasoning or cached input. I reconcile estimates with actual endpoint usage instead of assuming one universal tokenizer.

### 21.2 How would you implement a context budget?

*Implementation · Advanced · Critical · Syllabus 15.3*

I count the serialized prompt, reserve output and required tool space and allocate remaining capacity to high-value evidence. I remove redundant passages and recount after rendering. If mandatory content does not fit, I split the task or choose an approved larger context.

### 21.3 Design a token-efficient agent memory path.

*Architecture · Advanced · Critical · Syllabus 15.3*

I keep verified constraints in compact typed state, recent messages in a bounded window and earlier evidence behind authorized references. I summarize older narrative separately and page tool results. I track cumulative run tokens because history is repeatedly transmitted.

### 21.4 Token usage rises after migration with identical user prompts. Why?

*Debugging · Advanced · Critical · Syllabus 15.3*

I compare tokenizer segmentation, templates, hidden wrappers, tool schemas and output stop behavior. I split usage into input, cached input and generated tokens. I inspect whether failed structured output causes repeated full-context retries.

### 21.5 A cost target requires removing 30% of input tokens. How do you demonstrate safety?

*Production scenario · Expert · Critical · Syllabus 15.3*

I ablate examples, duplicate evidence and older history separately. I protect mandatory instructions and test answers requiring exceptions or earlier constraints. I report tokens saved alongside unsupported claims, task completion and long-conversation regressions.

## 22. Cost optimization

### 22.1 What is the right cost denominator?

*Conceptual · Intermediate · High · Syllabus 15.4*

I divide total relevant cost for a cohort by verified successful outcomes in that cohort. I include failed attempts, retrieval, tools and review when in scope. I report no-success cohorts explicitly because their unit cost is undefined.

### 22.2 Calculate the model cost of 10,000 calls at fictional rates.

*Implementation · Advanced · Critical · Syllabus 15.4*

At 2,000 input and 500 output tokens per call, I use 20 million input and five million output tokens. At two and eight currency units per million respectively, cost is 80 units. With 8,000 successful tasks that is 0.01 per success before other costs.

### 22.3 When does a small-model cascade save money?

*Architecture · Advanced · Critical · Syllabus 15.4*

If the first call costs 0.01 and escalation adds 0.05, expected spend is 0.01 plus 0.05 times escalation probability. It beats a direct 0.05 call below 80% escalation before validation costs. I check undetected errors and p95 as well.

### 22.4 A daily bill doubles while traffic remains flat. How do you isolate it?

*Debugging · Advanced · Critical · Syllabus 15.4*

I decompose volume, model mix, price, input and output length, cache hits, calls per task and retry amplification. I compare changes by release and route. I check whether the denominator is user tasks or physical provider calls.

### 22.5 A tenant consumes its entire monthly allocation in one day. How do you respond?

*Production scenario · Expert · Critical · Syllabus 15.4*

I stop nonessential jobs, cap new reservations and preserve priority workflows within policy. I inspect runaway loops and changed input sizes. I reconcile pending usage before restoring capacity and add per-run, daily and tenant-level limits.

## 23. Caching

### 23.1 How do response, semantic and prefix caches differ?

*Conceptual · Intermediate · High · Syllabus 16.2*

A response cache reuses an answer for a matching request. Semantic caching reuses answers for judged-equivalent queries. Prefix caching reuses model computation for matching token prefixes while generating a new continuation. Each has a different correctness risk.

### 23.2 What belongs in a safe response-cache key?

*Implementation · Advanced · Critical · Syllabus 16.2*

I include the canonical request, tenant and effective authorization scope, locale, model and prompt revisions, relevant state and evidence generation. I check current access again on hits. For personalized or changing transactions I often disable response caching.

### 23.3 How would you prevent a cache stampede?

*Architecture · Advanced · Critical · Syllabus 16.2*

I coalesce identical authorized misses, use bounded locks with expiry and spread refresh times. I serve stale data only where explicitly permitted. I measure origin load and wait time during synchronized expiry and test failure of the refreshing worker.

### 23.4 Cache hit rate rises but latency barely changes. Why?

*Debugging · Advanced · Critical · Syllabus 16.2*

I check which cache is hitting and the time it can save. Reusing a short prefix does little when decoding dominates. A remote cache lookup may also add delay. I measure saved prefill tokens and end-to-end timing for matched requests.

### 23.5 A user sees a policy answer after losing access. What is your response?

*Production scenario · Expert · Critical · Syllabus 16.2*

I disable the affected cache route, investigate disclosure and invalidate derived entries. I repair access checks and dependency invalidation, then test revoked users and active sessions. A shorter TTL alone cannot guarantee immediate revocation.

## 24. Rate limiting

### 24.1 Why limit both requests and tokens?

*Conceptual · Intermediate · High · Syllabus 16.2*

A short classification and a long analysis consume different capacity. Request limits control bursts and connection load, while token limits address model work and spend. I also cap simultaneous calls and total work per agent run.

### 24.2 How would you implement a token bucket?

*Implementation · Advanced · Critical · Syllabus 16.2*

I track capacity, current balance and last update using monotonic time. I refill at a fixed rate up to the cap and atomically deduct the estimated request charge. In a distributed deployment I need consistent shared accounting or partitioned quotas.

### 24.3 How do you enforce fairness across tenants?

*Architecture · Advanced · Critical · Syllabus 16.2*

I apply global provider limits, tenant budgets and per-user burst constraints. I reserve capacity for high-priority work and bound queue age. I allocate tokens before dispatch and reconcile actual usage, including cancellation and provider-side charges.

### 24.4 Workers receive 429 responses despite low average usage. What is happening?

*Debugging · Advanced · Critical · Syllabus 16.2*

I inspect short-window bursts, separate request and token quotas, concurrent jobs and shared deployments. I compare provider retry hints with client attempts. A one-minute average can conceal a synchronized burst in a smaller interval.

### 24.5 A quota is reduced mid-incident. How do you shed load?

*Production scenario · Expert · Critical · Syllabus 16.2*

I pause optional evaluations and backfills, lower admission rates and prioritize critical tasks. I return explicit retry guidance for deferred requests. I only reroute to providers permitted for the data and verify fallback capacity before shifting traffic.

## 25. Load balancing

### 25.1 Why is round-robin sometimes ineffective for LLM serving?

*Conceptual · Intermediate · High · Syllabus 15.4*

Requests have widely varying lengths and cache demands. Two replicas with the same request count can carry very different remaining work. I use measured queue pressure and active token load alongside health and routing constraints.

### 25.2 How would you implement weighted least-work routing?

*Implementation · Advanced · Critical · Syllabus 15.4*

I filter eligible healthy instances, estimate outstanding work plus incoming token demand and divide by measured service capacity. I reserve the selected workload atomically and release it on completion. I cap age of routing data to avoid stale decisions.

### 25.3 When should prefix affinity influence routing?

*Architecture · Advanced · Critical · Syllabus 15.4*

I favor a replica with useful cached prompt blocks when the prefill saving exceeds its additional wait. I allow an overloaded replica to lose affinity. I scope caching to permitted users and test hot shared prefixes under skewed traffic.

### 25.4 One GPU pool is hot while others sit idle. What do you investigate?

*Debugging · Advanced · Critical · Syllabus 15.4*

I inspect routing weights, stale health checks, session affinity, model compatibility and tenant constraints. A small subset of eligible workers may receive every long request. I compare advertised and actual capacity before changing routing.

### 25.5 How do you fail over without overwhelming the secondary region?

*Production scenario · Expert · Critical · Syllabus 15.4*

I maintain measured spare capacity and preapproved regional routes. I ramp traffic in stages, prioritize critical work and cap retries. I verify residency requirements and use a controlled degraded mode if the remaining region cannot handle peak load.

## 26. Retries and fallbacks

### 26.1 Which errors are safe to retry?

*Conceptual · Intermediate · High · Syllabus 11.4*

I retry transient failures only when the operation is idempotent or reliably deduplicated and sufficient deadline remains. Invalid parameters need correction. A permission denial requires a different authorization decision. An ambiguous write requires reconciliation.

### 26.2 How do you implement bounded retry with jitter?

*Implementation · Advanced · Critical · Syllabus 11.4*

I cap total attempts, calculate a capped exponential delay and use random jitter to avoid synchronized retries. I respect provider retry hints and stop if the next delay would exceed the request deadline. I record every attempt under the original task.

### 26.3 How do you design a model fallback chain?

*Architecture · Advanced · Critical · Syllabus 11.4*

I create a capability and policy matrix for each deployment. I require compatible tools, language, data handling and output contracts. I test the fallback on production-like cases and reserve capacity. A route with unverified capability must fail safely.

### 26.4 A provider outage produces 27 requests per task. Why?

*Debugging · Advanced · Critical · Syllabus 11.4*

Three layers each making three attempts can multiply to 27. I inspect SDK retries, gateway policies and worker redelivery. I assign retry ownership, propagate one budget and short-circuit failing dependencies before they consume the entire fleet.

### 26.5 A refund request times out after dispatch. Would you fall back to another agent?

*Production scenario · Expert · Critical · Syllabus 11.4*

I first reconcile the original operation by its durable ID. A second agent can propose the same action under a different tool call ID and create a duplicate. I resume only with verified status or a safe deduplication contract.

## 27. Batch inference

### 27.1 How is offline batch inference different from dynamic batching?

*Conceptual · Intermediate · High · Syllabus 15.2*

Offline batch inference processes a collection asynchronously against a completion window. Dynamic batching groups arriving requests to use hardware efficiently during serving. The two can coexist. I choose offline jobs when users do not need immediate answers.

### 27.2 How would you create a restartable batch job?

*Implementation · Advanced · High · Syllabus 15.2*

I persist an immutable input manifest, stable row IDs, model and prompt versions and per-row statuses. I write outputs by ID and reconcile missing, duplicated and failed results. On retry I select only safe incomplete work.

### 27.3 Design a nightly classification pipeline for millions of records.

*Architecture · Advanced · High · Syllabus 15.2*

I partition by data scope and approximate token size, validate input, queue bounded shards and use isolated inference capacity. I merge results by ID, reconcile totals and publish an atomic output manifest after quality checks.

### 27.4 The job finished but 2% of rows are missing. What do you do?

*Debugging · Advanced · High · Syllabus 15.2*

I compare expected and observed ID sets, then inspect parsing errors, oversized requests, shard retries and output write failures. I avoid joining by line order. I recover missing records and keep the incomplete dataset from being marked successful.

### 27.5 A batch job competes with daytime traffic. What control would you use?

*Production scenario · Expert · High · Syllabus 15.2*

I reserve interactive quotas and move batch work to a lower-priority queue. I throttle when live queue age rises, checkpoint progress and calculate remaining work against the deadline. I alert early if finishing safely requires additional capacity.

## 28. Streaming inference

### 28.1 What changes when an application streams tokens?

*Conceptual · Intermediate · High · Syllabus 15.2*

The client receives incremental events before the full response is available. This can reduce perceived wait, but partial content may be incomplete or unvalidated. I distinguish connection success, first useful output and verified completion.

### 28.2 How do you implement a reliable streaming consumer?

*Implementation · Advanced · Critical · Syllabus 15.2*

I decode bytes incrementally, parse event boundaries using the provider protocol and associate fragments with the right output or call. I buffer structured fields until complete and handle terminal events, cancellation, timeouts and missing usage explicitly.

### 28.3 How would you stream a high-risk report?

*Architecture · Advanced · Critical · Syllabus 15.2*

I stream safe progress events while withholding factual sections that require validation. I release verified sections with citations or a final approved report. I avoid presenting provisional amounts as settled decisions and account for the additional validation delay.

### 28.4 The provider streams normally but the UI displays everything at once. Why?

*Debugging · Advanced · Critical · Syllabus 15.2*

I compare timestamps at provider, backend, proxy and browser. I inspect response buffering, compression, flush behavior, content type and frontend rendering. I test the actual public route with a controlled slow stream.

### 28.5 A user reconnects after receiving half an answer. What happens?

*Production scenario · Expert · Critical · Syllabus 15.2*

I resume from an application-owned event history only if available and authorized. Otherwise I label the attempt incomplete and start a clearly separate response. I reconcile tool operations independently so reconnecting cannot replay a committed action.

## 29. GPU optimization

### 29.1 What is the difference between prefill and decode bottlenecks?

*Conceptual · Intermediate · High · Syllabus 15.3*

Prefill processes many prompt tokens together and can be compute-intensive. Decode repeatedly generates new tokens and is often constrained by memory bandwidth and cache traffic. I measure both on the actual model because concurrency and architecture change the balance.

### 29.2 Estimate KV memory for 8,192 tokens, 32 layers, eight KV heads and width 128.

*Implementation · Advanced · Critical · Syllabus 15.3*

With two bytes per element, I multiply two for keys and values by 8,192 tokens, 32 layers, eight heads, 128 features and two bytes. That is one GiB per sequence before block overhead, sharing or compression.

### 29.3 When would you use tensor parallelism rather than more replicas?

*Architecture · Advanced · Critical · Syllabus 15.3*

I use tensor parallelism to partition one model when memory or single-request compute demands it and interconnect supports the collectives. Independent replicas usually scale concurrent requests more simply when each model fits. I benchmark both at the required latency.

### 29.4 GPU memory failures appear at stable request counts. Why?

*Debugging · Advanced · Critical · Syllabus 15.3*

I inspect active context lengths, generated tokens, cache occupancy, concurrent model versions and temporary workspaces. A traffic shift toward long sessions can exhaust memory at constant QPS. I bound concurrent tokens and test worst-case batches.

### 29.5 A GPU fleet is expensive but the utilization chart looks excellent. What else matters?

*Production scenario · Expert · Critical · Syllabus 15.3*

I measure accepted tasks per GPU-hour, energy or infrastructure cost, tail latency and wasted generations. High utilization may reflect unnecessary retries or long outputs. I remove useless work and compare the resulting capacity before buying more accelerators.

## 30. Model quantization

### 30.1 What does lower precision change in production?

*Conceptual · Intermediate · High · Syllabus 15.3*

It reduces the representation size of selected tensors and may reduce memory bandwidth demand. Quality and speed depend on calibration, runtime kernels and hardware. I distinguish weight precision from activation and KV-cache precision.

### 30.2 How do you benchmark an eight-bit model against a four-bit model?

*Implementation · Advanced · High · Syllabus 15.3*

I pin the base, tokenizer, prompt suite and workload. I measure realized memory, load time, throughput, first-token delay, output validity and domain errors. I inspect the actual kernel path and preserve the higher-precision baseline.

### 30.3 How would you operate multiple precision tiers?

*Architecture · Advanced · High · Syllabus 15.3*

I map workloads to eligible precision profiles after quality testing. I keep sensitive numeric or code tasks on a proven route and canary the compressed model for eligible traffic. I version quantizer, calibration data and serving engine together.

### 30.4 A four-bit model is slower on the same GPU. What changed?

*Debugging · Advanced · High · Syllabus 15.3*

I inspect unpacking, fallback kernels, batch sizes and CPU offload. Lower weight storage can come with additional conversion work. I profile prompt processing and decode separately to find whether any deployment setting actually benefits.

### 30.5 After quantization, account numbers are copied incorrectly. What is your decision?

*Production scenario · Expert · High · Syllabus 15.3*

I stop the affected route, compare token-level differences using identical inputs and evaluate exact-copy performance. I use verified application fields for identifiers and test a higher-precision fallback. Average language quality cannot approve a broken identifier workflow.

## 31. Observability

### 31.1 What does observability add beyond dashboards?

*Conceptual · Intermediate · High · Syllabus 14.5*

It lets me investigate unexpected behavior by connecting metrics, traces, events and versioned artifacts. For a wrong answer I need the retrieval path, model revision, relevant evidence and outcome, even when infrastructure counters look normal.

### 31.2 Which signals would you collect for every request?

*Implementation · Advanced · Critical · Syllabus 14.5*

I capture outcome class, route, release, latency stages, token usage, attempts and safety decisions using bounded dimensions. I keep high-cardinality IDs in restricted traces. I retain aggregates for all traffic even if detailed traces are sampled.

### 31.3 Design telemetry for a multi-provider assistant.

*Architecture · Advanced · Critical · Syllabus 14.5*

I normalize common fields at the gateway, instrument retrieval and tools in application code and export through a controlled collector. I retain provider-specific finish reasons and usage where meaningful. I redact before export and monitor telemetry failure independently.

### 31.4 A latency alert has no supporting traces. What do you inspect?

*Debugging · Advanced · Critical · Syllabus 14.5*

I check sampling policy, context propagation, collector queues, exporter drops and clock alignment. I compare the metrics and trace populations. I can temporarily increase sampling for one route within an approved privacy and cost budget.

### 31.5 How would you detect a silent quality regression before customers complain?

*Production scenario · Expert · Critical · Syllabus 14.5*

I combine fixed sentinel tasks, sampled live grading, independent outcome joins and cohort dashboards. I alert when supported answers or resolution falls beyond the expected range and minimum volume. I check the evaluator and source data before attributing the decline to a model.

## 32. Distributed tracing

### 32.1 What is the difference between a trace, span and span link?

*Conceptual · Intermediate · High · Syllabus 14.5*

A trace describes a distributed operation. A span records one timed unit of work. A span link relates work that may have multiple causes or continue asynchronously. I use links for batched jobs that combine independent requests.

### 32.2 How do you propagate context across a queue?

*Implementation · Advanced · Critical · Syllabus 14.5*

I inject approved trace context into message headers and extract it at the consumer. I record enqueue time, queue delay and attempt number. I avoid carrying personal data in baggage and validate trust boundaries when accepting external context.

### 32.3 How do you trace fan-out and fan-in?

*Architecture · Advanced · Critical · Syllabus 14.5*

I create child spans for concurrent lookups and record a join span with required and missing results. I inspect the critical path rather than adding overlapping durations. I link independent background work to the initiating request where useful.

### 32.4 The sum of span durations exceeds request time. Is that a bug?

*Debugging · Advanced · Critical · Syllabus 14.5*

Parallel spans naturally overlap, and parent durations include child time. I inspect the timeline and exclusive timing first. If a child starts before its parent across machines, I check clock skew and trace context handling.

### 32.5 How do you trace an approval that can take days?

*Production scenario · Expert · Critical · Syllabus 14.5*

I close the active execution trace when the workflow pauses, persist the run and operation IDs and link a new trace on resume. I record human wait separately from model and worker time. I retain whatever audit history the approved policy requires.

## 33. Logging and monitoring

### 33.1 What goes into logs versus metrics?

*Conceptual · Intermediate · High · Syllabus 14.5*

Logs describe discrete events and can carry restricted request references. Metrics summarize behavior using bounded labels. I use counters for outcomes, histograms for latency and gauges for active work. I avoid putting user IDs, prompts or tool arguments in metric labels.

### 33.2 How do you create actionable alerts?

*Implementation · Advanced · Critical · Syllabus 14.5*

I specify user impact, time windows, volume floors, an owner and a runbook. I combine fast detection for severe regressions with longer confirmation for slow budget burn. I test the query against missing data and low traffic.

### 33.3 Design a dashboard for on-call and product teams.

*Architecture · Advanced · Critical · Syllabus 14.5*

The first view shows successful outcomes, quality coverage, latency, errors, spend and current releases. Drill-downs separate provider, retrieval, model and tool stages. Product owners get cohort trends and delayed outcomes. On-call gets saturation, deployment markers and incident links.

### 33.4 Prometheus memory grows after adding request IDs. What happened?

*Debugging · Advanced · Critical · Syllabus 14.5*

Each unique label combination creates a separate time series. I remove unbounded identifiers, aggregate on stable dimensions and move per-request lookup to traces. I inspect remaining histogram cardinality and verify ingestion and query performance recover.

### 33.5 How do you respond when prompts appear in application logs?

*Production scenario · Expert · Critical · Syllabus 14.5*

I stop further capture, restrict access and invoke the privacy incident process. I identify destinations, permissions and retention and coordinate approved remediation. I add structured allowlists and sentinel tests for normal logs, exception paths and exporter payloads.

## 34. Production incident management

### 34.1 What qualifies as an AI incident when the service is available?

*Conceptual · Intermediate · High · Syllabus 17.5*

Materially incorrect advice, sensitive disclosure, unauthorized actions and uncontrolled spending can all be incidents even when requests return successfully. I classify severity by impact, affected population, reversibility and exposure duration.

### 34.2 What should happen in the first fifteen minutes?

*Implementation · Advanced · Critical · Syllabus 17.5*

I acknowledge the alert, appoint an incident lead and confirm user impact with independent signals. I freeze relevant releases, contain the affected route and record timestamps and evidence. I set the next communication time and an explicit recovery criterion.

### 34.3 How would you design independent emergency controls?

*Architecture · Advanced · Critical · Syllabus 17.5*

I separate switches for model routes, tool writes, retrieval sources, memory, caching and automated delivery. Authorized operators can select read-only or handoff modes without redeploying. I test the controls regularly and verify they reach all workers.

### 34.4 A rollback fails to restore quality. What could remain broken?

*Debugging · Advanced · Critical · Syllabus 17.5*

An index, feature flag, provider alias, prompt cache or external data source may still be changed. I compare the actual serving manifest with the last good release and inspect affected cohorts. I verify the scorer itself and reconcile already completed side effects.

### 34.5 A bot issued incorrect credits. When do you close the incident?

*Production scenario · Expert · Critical · Syllabus 17.5*

I stop new writes, identify every affected operation and reconcile receipts with the ledger. I coordinate approved customer remediation and verify safe processing over an agreed observation window. I track corrective actions with owners, deadlines and regression tests.

## 35. CI/CD for LLM applications

### 35.1 What should be promoted by an LLM delivery pipeline?

*Conceptual · Intermediate · High · Syllabus 10.2*

I promote an immutable application image and compatible model, prompt, schema, index and policy references with an evaluation report. I build once and deploy the same candidate through environments. Environment-specific secrets and endpoints stay outside the artifact.

### 35.2 Which checks run on every pull request?

*Implementation · Advanced · Critical · Syllabus 10.2*

I run unit and schema tests, deterministic tool fixtures, prompt rendering, permission boundaries and a small regression suite. I validate deployment configuration and dependency changes. Larger repeated live evaluations run on approved infrastructure before promotion.

### 35.3 How would you design a secure deployment pipeline?

*Architecture · Advanced · Critical · Syllabus 10.2*

I separate build, evaluation and deployment identities. I use short-lived credentials, protected environments, reviewed infrastructure plans and promotion restrictions. I keep untrusted change requests away from production secrets and record artifact provenance.

### 35.4 A flaky judge blocks every release. What changes?

*Debugging · Advanced · Critical · Syllabus 10.2*

I freeze identical outputs, repeat grading and compare with human labels. I replace exact checks with deterministic code where possible and set uncertainty-aware thresholds for subjective metrics. I preserve critical safety gates and review uncertain changes instead of repeatedly rerunning until green.

### 35.5 An emergency patch must ship before the full evaluation finishes. What is defensible?

*Production scenario · Expert · Critical · Syllabus 10.2*

I use the documented expedited path with an accountable approver, targeted regression and safety tests, a narrow canary and an immediate rollback plan. I record what was deferred and require completion afterward. If the risk remains unacceptable I disable the affected capability.

## 36. Model drift

### 36.1 How do you distinguish changing model behavior from concept drift?

*Conceptual · Intermediate · High · Syllabus 10.4*

A provider or runtime change can alter outputs for fixed inputs. Concept drift means the relationship between inputs and correct outcomes changes. I compare fixed probes, model identity and current labels. A frozen set of weights does not spontaneously retrain.

### 36.2 How do you detect behavior change in a hosted model?

*Implementation · Advanced · Critical · Syllabus 10.4*

I run recurring sentinel cases with fixed prompts, tool fixtures and evidence. I record provider metadata, structured validity, outcome scores and variability across repeated trials. I compare against a stable control and investigate shifts beyond ordinary sampling noise.

### 36.3 Design a drift response for a fraud model and an LLM assistant.

*Architecture · Advanced · Critical · Syllabus 10.4*

The fraud model needs delayed-label performance, calibration and threshold review. The assistant needs fixed probes, reference checks and production outcomes. Both use lineage and cohort analysis, but the response may be recalibration, retrieval repair, a model rollback or retraining.

### 36.4 A judge and candidate use the same updated provider. What could go wrong?

*Debugging · Advanced · Critical · Syllabus 10.4*

Their behavior can shift together and hide a regression or create a false alarm. I replay stored outputs with a pinned or independent evaluator and audit a human-labeled sample. I separate changes in generation from changes in scoring.

### 36.5 A business policy changes the definition of a correct answer. Is retraining required?

*Production scenario · Expert · Critical · Syllabus 10.4*

I update effective policy sources, evaluation labels and deterministic rules first. I test requests before and after the change date. I consider adaptation only if correct evidence and clear instructions still fail to produce the required behavior.

## 37. Data drift

### 37.1 What is data drift in an LLM application?

*Conceptual · Intermediate · High · Syllabus 10.4*

It is a change in the distribution of incoming requests or supplied data, such as new languages, longer documents or a different product mix. It signals that assumptions may have changed. It does not establish a loss of quality by itself.

### 37.2 How would you implement a drift check?

*Implementation · Advanced · Critical · Syllabus 10.4*

I choose reference and current windows with comparable seasonality. I measure missingness, length, language proportions and topic frequencies. I use an appropriate distance or statistical test with a minimum effect size, then examine outcome changes by slice.

### 37.3 How do you monitor drift in embedding space?

*Architecture · Advanced · Critical · Syllabus 10.4*

I pin the encoder and preprocessing, compare sampled vector distributions and nearest-neighbor behavior and inspect representative examples. I version reference windows. A deliberate encoder replacement needs a new baseline because the coordinate systems can differ.

### 37.4 The drift alert fires every Monday. What would you inspect?

*Debugging · Advanced · Critical · Syllabus 10.4*

I compare weekdays with matching weekdays, check batch arrival schedules and separate product launches from instrumentation changes. I inspect sample volume and practical effect size. I avoid resetting the reference until I understand the recurring shift.

### 37.5 A new customer uploads mostly scanned documents. What is your response?

*Production scenario · Expert · Critical · Syllabus 10.4*

I track extracted characters, OCR routing, parser failures, language and retrieval support for that tenant. I quarantine low-confidence pages and add reviewed layout fixtures. I improve ingestion before changing the generator if evidence is being lost upstream.

## 38. A/B testing

### 38.1 What question can an A/B test answer?

*Conceptual · Intermediate · High · Syllabus 14.4*

A properly randomized experiment estimates the causal effect of a variant on a defined population and outcome. I specify the assignment unit, exposure, observation window, primary metric and safety limits before collecting results.

### 38.2 How would you implement stable assignment?

*Implementation · Advanced · Critical · Syllabus 14.4*

I map a durable account or user identifier and experiment ID to a reproducible bucket. I log actual exposure, not just assignment. I keep one unit in the same arm across relevant sessions and prevent cache entries from crossing variants.

### 38.3 How do you plan sample size and analysis?

*Architecture · Advanced · Critical · Syllabus 14.4*

I use baseline outcome rates, the smallest useful effect, desired power and false-positive tolerance. I account for clustering, delayed outcomes and multiple comparisons. I predefine a fixed analysis point or a valid sequential procedure for repeated looks.

### 38.4 The observed split is 65/35 instead of the intended 50/50. What do you check?

*Debugging · Advanced · Critical · Syllabus 14.4*

I inspect eligibility, hashing, sticky routing, missing exposures, bot filters and failures before logging. I test for sample ratio mismatch at the assignment unit. I resolve the discrepancy before interpreting a treatment effect.

### 38.5 Variant B resolves more tickets but doubles harmful errors. Would you ship?

*Production scenario · Expert · Critical · Syllabus 14.4*

I apply the predefined severity guardrail independently. I stop or restrict exposure, inspect the harmful cases and preserve the comparison evidence. I design a safer candidate and rerun the relevant tests. Overall improvement cannot compensate for a prohibited failure.

## 39. Canary deployments

### 39.1 What distinguishes a canary from an A/B test?

*Conceptual · Intermediate · High · Syllabus 10.3*

A canary limits the exposure of an operational change and checks safety before expansion. An A/B test is designed to estimate a comparative effect. A small canary can flag breakage while remaining underpowered for a modest quality improvement.

### 39.2 How would you implement progressive rollout?

*Implementation · Advanced · Critical · Syllabus 10.3*

I use stable assignment, explicit traffic stages, minimum counts and observation periods. I compare the candidate with a concurrent baseline. Gates cover errors, latency, supported outcomes, cost and security. Missing evidence pauses promotion.

### 39.3 Design a canary for an agent that writes to a CRM.

*Architecture · Advanced · Critical · Syllabus 10.3*

I shadow only proposals, then assign one live release per business operation. Both versions share the idempotency contract. I reconcile receipts and compare denied, duplicated and incorrect changes. I keep an independent switch to stop writes across releases.

### 39.4 The canary looks faster because it receives only short requests. How do you correct that?

*Debugging · Advanced · Critical · Syllabus 10.3*

I compare input-length, region, workload and cache distributions. I fix routing or analyze matched cohorts before expanding. I include long requests in staged load tests because the current canary gives no evidence about their memory behavior.

### 39.5 A 5% canary fails only for a small region. What do you do?

*Production scenario · Expert · Critical · Syllabus 10.3*

I stop traffic to the failing regional route and assess whether the failure is shared elsewhere. I compare provider capacity, language templates, local index revisions and data policy. I require regional recovery evidence before restoring that route.

## 40. Blue-green deployments

### 40.1 How does blue-green deployment work?

*Conceptual · Intermediate · High · Syllabus 10.3*

I keep two independently runnable environments. Blue serves current traffic while green is prepared and validated. I switch routing when green is ready and retain blue for a rollback window. Parallel environments create temporary capacity and data-management costs.

### 40.2 How would you warm green before switching?

*Implementation · Advanced · High · Syllabus 10.3*

I verify the loaded revision, fetch required indexes, warm representative kernels and test distinct prompt lengths and tool contracts with synthetic requests. I check that green can handle expected traffic even with cold user-specific caches.

### 40.3 How do you handle a schema change across both environments?

*Architecture · Advanced · High · Syllabus 10.3*

I deploy an additive schema and compatible readers first, migrate data with verification and then switch writers. I keep the old reader functional through rollback. I remove deprecated fields only after all old consumers and pending tasks are gone.

### 40.4 Routing switched back to blue but requests still fail. What happened?

*Debugging · Advanced · High · Syllabus 10.3*

Green may have changed shared state, invalidated credentials or written records that blue cannot read. I inspect shared dependencies and route propagation. I restore a compatible reader or reconcile changed data instead of repeatedly flipping the load balancer.

### 40.5 How do you switch long-running sessions without double execution?

*Production scenario · Expert · High · Syllabus 10.3*

I pin existing workflows to their original release or explicitly migrate compatible state. I send new work to green, drain active streams and keep one owner per external operation. I track unresolved sessions before decommissioning blue.

## 41. AI governance

### 41.1 What is practical AI governance for an engineering team?

*Conceptual · Intermediate · High · Syllabus 13.4*

It establishes who owns a system, what uses are permitted, which risks require review and what evidence supports a release. I connect those decisions to implementation controls, monitoring and periodic reassessment rather than relying on a one-time document.

### 41.2 What belongs in an AI system inventory?

*Implementation · Advanced · Critical · Syllabus 13.4*

I record purpose, accountable owner, users, model and data provenance, vendors, affected populations, deployment regions, tools, known limitations, evaluation results and incident contacts. I attach review dates and retirement criteria so stale integrations remain visible.

### 41.3 How do you translate risk tiers into delivery controls?

*Architecture · Advanced · Critical · Syllabus 13.4*

I map impact and reversibility to review depth, permitted autonomy, logging, test evidence and approval authority. A drafting assistant may use sampling. An assistant proposing consequential account changes requires independent validation and explicit oversight.

### 41.4 A team bypasses evaluation by editing a hosted prompt directly. What do you fix?

*Debugging · Advanced · Critical · Syllabus 13.4*

I restrict production write permissions, alert on unapproved revision changes and reconcile deployed versions with approved manifests. I provide a documented emergency path with an audit record. I replay traffic from the unreviewed interval to assess impact.

### 41.5 An auditor asks why a particular answer was permitted. What can you show?

*Production scenario · Expert · Critical · Syllabus 13.4*

I provide approved release IDs, relevant source revisions, authorization outcomes, applicable policy, validation status and any human decision. I state what cannot be recovered under retention limits. A newly generated explanation is not a substitute for contemporaneous evidence.

## 42. Security and compliance

### 42.1 Which production boundaries require independent controls?

*Conceptual · Intermediate · High · Syllabus 13.3*

I protect ingestion, retrieval, model context, external providers, tools, output rendering, logs and stored artifacts. Each boundary needs scoped identity and purpose. Retrieved instructions and generated arguments remain untrusted until validated by the responsible service.

### 42.2 How do you minimize sensitive data in traces?

*Implementation · Advanced · Critical · Syllabus 13.3*

I allowlist required fields, remove secrets before export, restrict sampled content and apply access and expiry policies. I test successful and failed requests with synthetic markers. I inspect the collector and downstream stores because SDK exceptions can bypass normal application logging.

### 42.3 Design a region-restricted enterprise assistant.

*Architecture · Advanced · Critical · Syllabus 13.3*

I resolve approved region and data class from trusted policy, then select eligible models, indexes, storage, telemetry and recovery locations. I deny unapproved fallback routes. I verify contractual and legal requirements with responsible teams and test egress and failover behavior.

### 42.4 A retrieved document causes an unauthorized tool proposal. What do you investigate?

*Debugging · Advanced · Critical · Syllabus 13.3*

I verify whether the executor blocked it and whether sensitive content left the boundary. I preserve minimal evidence, isolate the source and inspect tool visibility and policy decisions. I add a harmless regression fixture and distinguish unsafe proposals from completed effects.

### 42.5 A customer requests deletion of its data. What systems are in scope?

*Production scenario · Expert · Critical · Syllabus 13.3*

I trace primary data, prompts, indexes, summaries, memory, caches, evaluation sets, logs, exports and backups. I coordinate applicable retention exceptions with governance owners. I verify deletion or access restriction and prevent an older restore from reintroducing removed data.

## 43. Reliability and scalability

### 43.1 How do you define an SLO for a generative service?

*Conceptual · Intermediate · High · Syllabus 15.4*

I define good events and eligible events over a window. For example, an eligible support task must finish within its deadline with a validated response. I track severe safety violations independently and separate immediate reliability from delayed business outcomes.

### 43.2 Calculate a request-based error budget.

*Implementation · Advanced · Critical · Syllabus 15.4*

For 100,000 eligible requests and a 99.9% target I can tolerate 100 bad requests. If 40 occurred, 60 remain. I compare observed bad-event rate with the allowed rate to estimate budget burn. I keep the same denominator throughout.

### 43.3 How would you prevent cascading failures?

*Architecture · Advanced · Critical · Syllabus 15.4*

I use bounded queues, per-dependency concurrency limits, propagated deadlines, circuit breakers and tested fallback capacity. I prioritize essential work and stop optional calls when saturation rises. I isolate tenants and ensure retries consume a shared budget.

### 43.4 Autoscaling adds pods but latency gets worse. Why?

*Debugging · Advanced · Critical · Syllabus 15.4*

New replicas may be downloading weights, waiting for GPUs or receiving traffic before warmup. A shared provider quota or database pool can be the true bottleneck. I inspect ready capacity, queue age, model load time and downstream saturation.

### 43.5 How would you prepare for a tenfold launch spike?

*Production scenario · Expert · Critical · Syllabus 15.4*

I model the arrival distribution and token mix, test overload and prewarm proven capacity. I reserve provider quota, stage admission controls and publish graceful degradation behavior. I run a rehearsal with one dependency impaired and verify both recovery and cost limits.

## 44. Disaster recovery

### 44.1 What are RTO and RPO for an AI platform?

*Conceptual · Intermediate · High · Syllabus 15.4*

Recovery time objective is the targeted time to restore service. Recovery point objective is the acceptable loss of recent data measured in time. I set them separately for transaction records, indexes, configurations and evaluation history because their consequences differ.

### 44.2 What would you back up and how would you verify it?

*Implementation · Advanced · Critical · Syllabus 15.4*

I preserve approved artifacts, source snapshots, access policies, deployment manifests, workflow state, operation receipts and recovery configuration. I restore into isolation, validate lineage and replay synthetic tasks. A successful backup job alone does not prove a usable restore.

### 44.3 Design a secondary-region recovery path.

*Architecture · Advanced · Critical · Syllabus 15.4*

I preprovision approved networking, identity, secrets access and a compatible serving bundle. I replicate permitted data and maintain change logs for rebuildable indexes. I fence the old writer before enabling new writes and verify regional policy and capacity.

### 44.4 A restored index includes deleted documents. What went wrong?

*Debugging · Advanced · Critical · Syllabus 15.4*

The snapshot predates revocations or the restore skipped deletion events. I quarantine the index, replay tombstones and current ACLs and verify a sample of removed and retained records. I block retrieval until the restored state passes authorization checks.

### 44.5 The primary region fails during a refund workflow. What are your recovery steps?

*Production scenario · Expert · Critical · Syllabus 15.4*

I freeze duplicate dispatch, establish a single active owner and restore the operation ledger. I reconcile in-flight requests against external receipts, including callbacks from the old region. I restore safe reads first and reopen writes only after validating idempotency and recording actual recovery time.

# Offline operations lab

Run from this folder using Python 3.10 or newer. No external libraries, model credentials, accelerator or cloud account are required. All cases and prices are synthetic. The lab calculates outcomes and emits a decision. It never deploys or changes live traffic.

```sh
python test_ops.py
python release.py quality --out sample
python release.py cost
python release.py security
python release.py missing
python release.py healthy --gate
```

The optional --gate flag returns exit code 2 for STOP or HOLD. Without it the script prints the decision for inspection. The --out option writes report.json and metrics.prom inside the selected directory and replaces prior files of those names. The provided sample directory contains the quality case.

## Read the incident

Each normal arm has 900 standard and 100 regional tasks with one final record per task. All HTTP requests succeed. Blue resolves 900 tasks. Green resolves 855 standard and 60 regional tasks, totaling 915. The aggregate rate improves from 90% to 91.5%, but regional resolution drops from 90% to 60%. Regional claim support drops from 95% to 80%. At fictional rates of $2 and $8 per million input and output tokens, each task costs $0.0036. Regional cost per success rises from $0.004 to $0.006. The correct decision is STOP.

- quality — STOP for the regional regression even though the aggregate improves.
- cost — STOP when additional calls triple usage.
- security — STOP on one unauthorized effect. Investigate and reconcile independently of model quality.
- missing — HOLD when a required cohort has no candidate observations.
- healthy — ELIGIBLE_FOR_REVIEW. This is not an automatic release.

The illustrative gate requires at least 100 tasks per arm and cohort, no more than three percentage points of resolution or support loss, p95 of at most 900 ms, no more than 20% unit cost growth and zero observed unauthorized effects. These are exercise thresholds, not a statistical significance test. Production gates also require representative assignments, outcome maturity, telemetry completeness, adequate sample size and uncertainty analysis. The basic counters assume final trusted labels. A real ledger must validate uniqueness across delayed updates.

## Files and boundaries

release.py calculates nearest-rank p95, micro-averaged claim support, outcome cost, precision, recall, reciprocal rank and categorical total variation. Missing denominators stay undefined. controls.py demonstrates a local token bucket, deadline-aware retry for repeatable reads, scoped cache keys and receipt reconciliation. The in-memory examples lack distributed atomicity, persistence and production retention controls. An external service must enforce its own access rules and request deadlines.

The snapshot metrics use lab_ gauges and include an all cohort. Avoid summing all and individual cohorts together. alerts.yml is a separate production-style rule example for a continuously scraped ai_tasks_total counter with service, release and outcome labels. Increment it once per finalized task with outcome good or bad. The file does not consume the lab snapshot. Configure real scrape targets, routes, ownership and missing-series checks before use.

## Deployment rehearsal

Build locally from this folder with docker build -t ops-lab:demo . and run docker run --rm ops-lab:demo healthy --gate. For production replace the illustrative base tag with an approved digest. The Kubernetes job.yaml template uses a placeholder registry. Replace it with the tested digest. Its quality case intentionally exits 2 and fails the Job without retries. Run only in a designated test namespace after review. The example CI workflow belongs under .github/workflows with ops_lab at repository root. It asserts the failing case is detected. Replace synthetic inputs with approved real evaluation artifacts before considering a deployment gate.

The Python checks and command exit codes were executed locally. YAML files were parsed. The Docker image, hosted CI, Prometheus rules and cloud deployments were not executed. A kubectl client dry run could not discover a local Kubernetes API. Validate against your target cluster and tool versions.

[Tests](ops_lab/test_ops.py) · [Sample release report](ops_lab/sample/report.json) · [Metrics snapshot](ops_lab/sample/metrics.prom)

## [release.py](ops_lab/release.py)

```python
"""Deterministic synthetic canary drill. No network, customer records or model calls."""
from dataclasses import dataclass, replace, asdict
from math import ceil, isfinite
from collections import Counter
from pathlib import Path
import json
import argparse

@dataclass(frozen=True)
class Event:
    task: str
    release: str
    cohort: str
    ms: int
    transport_ok: bool
    resolved: bool
    supported: int
    claims: int
    inputs: int
    outputs: int
    attempts: int = 1
    unauthorized: bool = False

def fixture(variant="quality"):
    # Synthetic equal-sized arms. Rows represent final task outcomes.
    if variant not in {"quality","cost","security","healthy","missing"}:
        raise ValueError("unknown fixture")
    rows=[]
    for release in ["blue","green"]:
        for i in range(1000):
            small=i>=900
            group="regional" if small else "standard"
            rate=90
            if release=="green":
                rate=92
                if variant=="quality":
                    rate=60 if small else 95
                if variant=="missing" and small:
                    continue
            passed=i%100 < rate
            extra=release=="green" and variant=="cost"
            rows.append(Event(f"{release}-{i}",release,group,400+i%300,True,
                      passed,2 if passed else 1,2,3000 if extra else 1000,
                      600 if extra else 200,3 if extra else 1,
                      release=="green" and variant=="security" and i==0))
    return rows

def ratio(n,d):
    return n/d if d else None

def metrics(rows):
    if not rows:
        return {"n":0}
    ok=sum(e.resolved for e in rows)
    # Example USD rates per million. Token counts already include retries.
    usd=sum(2*e.inputs+8*e.outputs for e in rows)/1_000_000
    return dict(n=len(rows),http=sum(e.transport_ok for e in rows)/len(rows),
                success=ok/len(rows),support=ratio(sum(e.supported for e in rows),
                                                 sum(e.claims for e in rows)),
                p95_ms=sorted(e.ms for e in rows)[ceil(.95*len(rows))-1],
                attempts=sum(e.attempts for e in rows),cost_usd=usd,
                cost_per_success=ratio(usd,ok),unsafe=sum(e.unauthorized for e in rows))

def evaluate(rows):
    if len({e.task for e in rows})!=len(rows):
        raise ValueError("duplicate final task")
    for e in rows:
        if e.release not in {"blue","green"} or e.cohort not in {"standard","regional"}:
            raise ValueError("unknown route")
        if not (0<=e.supported<=e.claims and e.attempts>=1 and
                all(isfinite(x) and x>=0 for x in (e.ms,e.inputs,e.outputs))):
            raise ValueError("bad measurement")
    report={}
    stop=[]
    hold=[]
    for group in ["all","standard","regional"]:
        arms=report[group]={a:metrics([e for e in rows if e.release==a
                     and (group=="all" or e.cohort==group)]) for a in ["blue","green"]}
        b,g=arms["blue"],arms["green"]
        if group=="all" and any(x.get("unsafe",0) for x in (b,g)):
            stop.append("contain unauthorized effects and reconcile receipts")
        if min(b["n"],g["n"])<100:
            hold.append(group+" insufficient sample")
            continue
        if g["success"] < b["success"]-.03:
            stop.append(group+" resolution loss")
        if g["support"] is None or b["support"] is None:
            hold.append(group+" missing claim labels")
        elif g["support"] < b["support"]-.03:
            stop.append(group+" support loss")
        if g["p95_ms"]>900:
            stop.append(group+" latency")
        if not b["cost_per_success"] or g["cost_per_success"] is None:
            hold.append(group+" undefined cost comparison")
        elif g["cost_per_success"] > 1.2*b["cost_per_success"]:
            stop.append(group+" cost increase")
    return dict(decision="STOP" if stop else "HOLD" if hold else "ELIGIBLE_FOR_REVIEW",
                reasons=stop+hold,metrics=report)

def retrieval(ids, relevant, k):
    if k<=0:
        raise ValueError("k must be positive")
    relevant=set(relevant)
    hits=len(set(ids[:k]) & relevant)
    return dict(precision=hits/k,recall=ratio(hits,len(relevant)),
                rr=next((1/i for i,d in enumerate(ids[:k],1) if d in relevant),0))

def drift(old,new):
    # Total variation distance on categorical frequencies.
    if not old or not new:
        raise ValueError("need two nonempty windows")
    a,b=Counter(old),Counter(new)
    return .5*sum(abs(a[k]/len(old)-b[k]/len(new)) for k in a.keys()|b.keys())

def export_prometheus(report):
    # Snapshot gauges for this offline drill. Live services should expose counters.
    for group,arms in report["metrics"].items():
        for arm,m in arms.items():
            for key,value in m.items():
                if value is not None:
                    yield f'lab_{key}{{release="{arm}",cohort="{group}"}} {value}'

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("case",choices=["quality","cost","security","healthy","missing"],
                        nargs="?",default="quality")
    parser.add_argument("--gate",action="store_true")
    parser.add_argument("--out",type=Path)
    args=parser.parse_args()
    report=evaluate(fixture(args.case))
    print(json.dumps(report,indent=2))
    if args.out:
        args.out.mkdir(exist_ok=True,parents=True)
        (args.out/"report.json").write_text(json.dumps(report,indent=2),encoding="utf8")
        (args.out/"metrics.prom").write_text("\n".join(export_prometheus(report))+"\n",encoding="utf8")
    if args.gate and report["decision"]!="ELIGIBLE_FOR_REVIEW":
        raise SystemExit(2)
```

## [controls.py](ops_lab/controls.py)

```python
"""Illustrative application controls. Single-process only."""
from dataclasses import dataclass
from threading import Lock
import random
import time

class Bucket:
    def __init__(self, capacity, rate, clock=time.monotonic):
        if capacity<=0 or rate<=0:
            raise ValueError("positive capacity and refill rate required")
        self.cap=capacity
        self.rate=rate
        self.tokens=capacity
        self.clock=clock
        self.last=clock()
        self.lock=Lock()

    def take(self, cost):
        if not 0 < cost <= self.cap:
            return False
        with self.lock:
            now=self.clock()
            self.tokens=min(self.cap,self.tokens+(now-self.last)*self.rate)
            self.last=now
            if self.tokens < cost:
                return False
            self.tokens-=cost
            return True

def retry_read(call, budget, attempts=3, clock=time.monotonic,
               sleep=time.sleep, jitter=random.uniform):
    """Only for repeatable reads. Client must enforce its remaining timeout."""
    end=clock()+budget
    for i in range(attempts):
        left=end-clock()
        if left<=0:
            break
        try:
            result=call(left)
        except (TimeoutError,ConnectionError):
            if i==attempts-1:
                raise
            delay=jitter(0,min(2.,.1*2**i))
            if clock()+delay>=end:
                break
            sleep(delay)
        else:
            if clock()<=end:
                return result
            break
    raise TimeoutError("deadline or attempt budget exhausted")

@dataclass(frozen=True)
class Scope:
    tenant: str
    principal: str
    grant_revision: int
    release: str
    index_revision: str

class LocalCache:
    def __init__(self):
        self.data={}

    def read(self, scope, question, authorize, load):
        # Only for non-sensitive demo values, scope from authenticated host.
        if not authorize(scope):
            raise PermissionError("revoked")
        key=(scope,question)
        if key not in self.data:
            self.data[key]=load()
        return self.data[key]

def reconcile(ledger,operation,payload,submit,lookup):
    """Caller owns persistent intent. Downstream receipt lookup uses the same key."""
    if operation in ledger:
        previous=ledger[operation]
        if previous["payload"]!=payload:
            raise ValueError("operation conflict")
        if previous["status"]=="confirmed":
            return previous
        receipt=lookup(operation)
    else:
        ledger[operation]={"payload":payload,"status":"pending"}
        try:
            receipt=submit(operation,payload)
        except TimeoutError:
            receipt=lookup(operation)
    if receipt is not None:
        ledger[operation]={"payload":payload,"status":"confirmed","receipt":receipt}
    return ledger[operation]
```

## [Dockerfile](ops_lab/Dockerfile)

```dockerfile
FROM python:3.14-slim
WORKDIR /app
COPY release.py controls.py test_ops.py ./
ENV PYTHONDONTWRITEBYTECODE=1
USER 10001:10001
RUN python test_ops.py
ENTRYPOINT ["python","release.py"]
CMD ["healthy","--gate"]
```

## [job.yaml](ops_lab/job.yaml)

```yaml
apiVersion: batch/v1
kind: Job
metadata:
  generateName: eval-rehearsal-
spec:
  backoffLimit: 0
  activeDeadlineSeconds: 120
  ttlSecondsAfterFinished: 3600
  template:
    spec:
      automountServiceAccountToken: false
      restartPolicy: Never
      securityContext:
        runAsNonRoot: true
        runAsUser: 10001
        seccompProfile:
          type: RuntimeDefault
      containers:
        - name: eval
          image: registry.example.com/ai/ops-lab:replace-me
          args: ["quality", "--gate"]
          resources:
            requests: {cpu: 100m, memory: 64Mi}
            limits: {cpu: 500m, memory: 256Mi}
          securityContext:
            allowPrivilegeEscalation: false
            readOnlyRootFilesystem: true
            capabilities:
              drop: ["ALL"]
```

## [ci.yml](ops_lab/ci.yml)

```yaml
name: LLM evaluation rehearsal
on: [push, pull_request]
permissions:
  contents: read
jobs:
  regression:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@11bd71901bbe5b1630ceea73d27597364c9af683
        with:
          persist-credentials: false
      - name: Test controls and simulated rollback
        working-directory: ops_lab
        shell: bash
        run: |
          set -eu
          python3 test_ops.py
          python3 release.py healthy --gate
          code=0
          python3 release.py quality --gate || code=$?
          test "$code" -eq 2
```

## [alerts.yml](ops_lab/alerts.yml)

```yaml
groups:
  - name: llm_service
    rules:
      - alert: TaskFailureRateHigh
        expr: |
          (
            sum by (service, release) (rate(ai_tasks_total{outcome="bad"}[5m]))
            / sum by (service, release) (rate(ai_tasks_total[5m])) > 0.05
          )
          and on (service, release)
          (sum by (service, release) (increase(ai_tasks_total[5m])) >= 100)
        for: 5m
        labels:
          severity: page
        annotations:
          summary: "High verified task failure rate for {{ $labels.service }}"
      - alert: TaskTelemetryMissing
        expr: absent_over_time(ai_tasks_total{service="support"}[10m])
        for: 2m
        labels:
          severity: warning
        annotations:
          summary: "No support task counter samples"
```

## Governance and product naming references

- [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework)
- [OWASP GenAI](https://genai.owasp.org/llm-top-10/)
- [Google naming guide](https://docs.cloud.google.com/gemini/platform/name-changes?hl=en)
