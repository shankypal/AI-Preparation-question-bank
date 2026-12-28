# Evaluation and monitoring lab

Use Python 3.11 or later. From the extracted evaluation_lab directory, run the standard-library tests and report first.

```sh
python tests.py
python evaluate.py
python evaluate.py --gate
```

The third command intentionally exits 1 because the candidate is unsafe. It writes report.json before exiting. A successful execution of the evaluator is different from a successful release decision. Never disable assertions in check_stack.py or monitor.py.

## Offline evaluation

1. Freeze cases.json. Each case includes a stable ID, task type, expected state, allowed actions, expected write count and two release outputs. The four RAG cases also have gold passage IDs and manually labeled required facts. The three agent episodes use simulated receipt counts. One additional case requires abstention.
2. Run evaluate.py. It deduplicates ranked IDs for precision and recall at three, scores context coverage and checks answer claims against the evidence map. The supplied ranked lists contain no duplicates. The answer score uses the first three supplied passages as the model context. Facts use exact IDs so the experiment requires no external judge.
3. Inspect report.json by ID. For returns, the candidate says both 30 and 60 days. The receipt passage is retrieved but the answer omits the requirement. For warranty, the coverage passage is missing. For refund, the expected single write appears twice. For hours, the baseline mentions receipt requirements. This is supported by retrieved text but irrelevant to the question.
4. Enforce the sample gate. Hold on any candidate violation, lower success than baseline, missing or sub-0.95 mean RAG faithfulness or p95 above four seconds. These illustrative thresholds do not constitute statistical confidence. A production gate should also require evaluation coverage by slice, a minimum case count, calibrated severity and fresh labels.
5. Practice a repair on a copy. Replace the candidate returns claims with 30d and proof. Restore coverage in the candidate warranty passages and parts in its claims. Make the refund tool list contain one refund and its write count one. Keep the hours improvement. Rerun the gate and explain why it changes. Actual fixes belong in the generator and executor. Never change expected labels just to pass a release.

## Operational monitoring

```sh
python -m pip install -r requirements.txt
python monitor.py --test
```

The exporter uses an OpenTelemetry in-memory tracer and the Prometheus Python client. The test checks 32 spans across 16 synthetic requests, including child relationships, plus a candidate violation counter. Run python monitor.py for the exporter alone at http://127.0.0.1:9108/metrics. Stop it with Ctrl+C. Trace durations are the execution time of this replay, not simulated user latency.

## Dashboard exercise

Docker Engine and Compose are required for this part. Initial setup downloads images and dependencies. No model key is needed. The Compose file publishes ports on localhost only and allows anonymous dashboard viewing. Keep it in an isolated local environment with synthetic data.

```sh
docker compose up -d --build
python check_stack.py
```

Open [Grafana](http://127.0.0.1:13030/d/ai-eval-replay) and [Prometheus alerts](http://127.0.0.1:19090/alerts). Allow roughly a minute for the query windows. The replay emits the same 16 observations every five seconds. Rates are synthetic replay volume, not independent traffic or model capacity. Reload edited fixtures with docker compose up -d --build. Never treat repeated fixtures as extra independent samples.

Six panels show task success, throughput, interpolated latency p95, violations per minute, estimated USD per request and RAG faithfulness. Expect the candidate to trigger ForbiddenOrDuplicateEffect and TaskSuccessLow. The third rule, ReplayUnavailable, checks scrape failure. No notification channel is configured. After practice run docker compose down. Use the optional --volumes flag only to discard disposable test data.

## Production pipeline

Approved cases → paired release replay → deterministic gates → calibrated judge → blind human disagreement review → shadow with writes disabled → limited canary → verified completion events → sampled case review → versioned regression suite.

For each request capture a logical ID, attempt ID, experiment assignment, resolved model and prompt, index snapshot, policy version, latency, usage and terminal receipt. Keep identifiers in restricted records. Limit metric labels to bounded dimensions. Minimize and redact data before telemetry leaves the service. Separate the evaluation budget from customer generation costs.

Run cheap checks on every task. Sample expensive grading by task type and risk. Maintain an independent representative sample for unbiased estimates. Track judge failures, human agreement and label delay. Route severe confirmed effects to an immediate stop and reconcile receipts. For gradual score changes verify sample sizes and traffic mix before rollback.

## Interpretation boundaries

The scorer uses manually annotated synthetic claim IDs. It does not extract or infer factual support from arbitrary text. Its relevant-claim share is a narrow exact-overlap proxy. Ranked context precision is the mean precision at observed hit ranks and is zero for no hits. Context recall uses required facts. Retrieval recall uses document IDs. Undefined ratios are excluded from means. The default dataset is fully labeled for the applicable metrics. Never interpret missing scores as passes.

Provider prices are hypothetical at $2 per million input tokens and $8 per million output tokens, with no tool fees. Costs include failed requests. Percentiles use nearest rank offline. The histogram in the dashboard estimates quantiles by interpolation. All outcomes are synthetic and the lab does not contact an LLM, execute financial actions or use real customer data.

Audited edition. Retrieval and evidence share the first three distinct ranked IDs. Required tools are separate from allowed tools. Any unscored RAG candidate also blocks release. Backend exercise 55 is intentionally a different metric, where duplicate results consume raw rank slots.
