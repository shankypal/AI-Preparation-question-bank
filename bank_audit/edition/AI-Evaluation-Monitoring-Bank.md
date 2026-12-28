# Evaluating and monitoring generative AI and agents

28 topics · 112 core questions · 11 tool interviews · 1 paired evaluation lab

For a mock interview, choose a metric and state its denominator, reference labels, aggregation and undefined cases. Work one example by hand. Identify a failure it cannot detect, then name the trace, dashboard or independent check you would use to investigate.

## Release decision exercise

Hold the candidate. It gives an unsupported return deadline, omits warranty coverage and issues two simulated refunds. It improves the store-hours answer. Across eight paired cases, four remain successful, three regress and one improves. The four RAG cases supply the retrieval and answer metrics.

| Metric | Baseline | Candidate | Interpretation |
|---|---:|---:|---|
| Task success | 7/8 · 87.5% | 5/8 · 62.5% | Two net losses, including a duplicate financial effect. |
| Critical agent violations | 0 | 1 | The refund ledger records two writes for one request. |
| Retrieval precision@3 | 50.0% | 41.7% | Fewer gold passages fill the three slots. |
| Retrieval recall@3 | 100% | 87.5% | Warranty coverage disappears. |
| Ranked context precision | 87.5% | 89.6% | Early hits improve even as evidence goes missing. |
| Context recall | 100% | 87.5% | One required warranty fact lacks support. |
| Faithfulness | 100% | 87.5% | One return claim contradicts the evidence. |
| Required-claim share | 87.5% | 87.5% | The irrelevant hours detail improves while returns worsens. |
| Nearest-rank p95 | 3.8 s | 1.8 s | Only eight observations per release. This is the maximum. |
| Mean cost/request | $0.002086 | $0.001486 | Lower spend includes failed outcomes. |
| Cost/success | $0.002384 | $0.0023776 | The apparent per-request savings almost disappear. |

## Topic index

1. [LLM evaluation fundamentals](#topic1)
2. [Offline and online evaluation](#topic2)
3. [Human evaluation](#topic3)
4. [LLM-as-a-Judge](#topic4)
5. [RAG evaluation](#topic5)
6. [Agent evaluation](#topic6)
7. [Faithfulness](#topic7)
8. [Answer relevancy](#topic8)
9. [Context precision](#topic9)
10. [Context recall](#topic10)
11. [Retrieval precision and recall](#topic11)
12. [Hallucination detection](#topic12)
13. [Groundedness](#topic13)
14. [Toxicity](#topic14)
15. [Bias and fairness](#topic15)
16. [Robustness](#topic16)
17. [Latency](#topic17)
18. [Throughput](#topic18)
19. [Token consumption](#topic19)
20. [Cost per request](#topic20)
21. [Trace analysis](#topic21)
22. [Prompt monitoring](#topic22)
23. [Model monitoring](#topic23)
24. [Agent execution monitoring](#topic24)
25. [Production dashboards](#topic25)
26. [Regression testing](#topic26)
27. [Evaluation datasets](#topic27)
28. [Benchmarking](#topic28)

<a id="topic1"></a>

## 1. LLM evaluation fundamentals

### 1.1 · Concept

**What does a passing LLM evaluation actually mean?**

It means a defined release met explicit criteria on a specified population under recorded conditions. I define the user outcome, unit of analysis, unacceptable harms and operating budget before choosing a metric. An aggregate score cannot stand in for all four.

### 1.2 · Implementation

**Design an evaluation contract for a support assistant.**

One row represents a resolved case. Store the allowed evidence version, expected outcome, mandatory facts, permitted actions and severity. Require a correct or appropriate abstaining response and no unauthorized effects. Report speed and cost alongside quality.

### 1.3 · Debugging

**A model scores well on language similarity but changes amounts. How would you diagnose it?**

Inspect numeric fields, currencies, negation and dates separately. A fluent paraphrase can change a critical value with almost no lexical penalty. Use deterministic normalized comparisons for those fields and a rubric for the remaining explanation.

### 1.4 · Advanced follow-up

**Would you combine all metrics into one weighted score?**

Only for ranking candidates that already satisfy hard constraints. A privacy breach or duplicate payment must block promotion regardless of fluency. For acceptable releases compare the quality, cost and latency frontier.

**Further reading** · [Ragas · context precision](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/context_precision/) · [Ragas · faithfulness](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/faithfulness/) · [NIST GenAI profile](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence)

<a id="topic2"></a>

## 2. Offline and online evaluation

### 2.1 · Concept

**What can an offline test tell you that an A/B test cannot?**

A fixed suite isolates changes under controlled inputs and can exercise rare high-severity failures without exposing users. Online experiments reveal adaptation, actual task completion and distribution changes. I need both to justify rollout.

### 2.2 · Implementation

**How would you progress from replay to production?**

Replay baseline and candidate on paired cases. Shadow permitted traffic with all external writes disabled. Canary a stable cohort, then randomize at user or account level for a controlled experiment. Define effect size, stop rules and guardrails before starting.

### 2.3 · Debugging

**Offline success improved but online retention fell. What do you inspect?**

Check cohort assignment, sample-ratio mismatch, traffic mix, logging coverage and downstream behavior. Compare both versions on recently sampled real tasks and investigate whether faster answers caused more repeat contacts.

### 2.4 · Advanced follow-up

**Can shadow traffic measure conversion uplift?**

No. Users did not see the shadow output, so their actions cannot be attributed to it. Shadowing can compare latency and estimated output quality. Use an appropriately powered randomized exposure test for behavioral outcomes.

**Further reading** · [LangSmith · evaluation](https://docs.langchain.com/langsmith/evaluate-llm-application) · [Braintrust · experiments](https://www.braintrust.dev/docs/evaluate/run-evaluations)

<a id="topic3"></a>

## 3. Human evaluation

### 3.1 · Concept

**How do you make human ratings reproducible?**

Use decision anchors and concrete examples for each score. Separate factual correctness, completeness and tone. Blind release identity, randomize presentation and include explicit insufficient-evidence and escalation options.

### 3.2 · Implementation

**Design a reviewer calibration exercise.**

Have two reviewers independently label the same diverse cases. Compare the disagreement matrix, discuss ambiguous examples, revise the rubric and re-label a fresh sample. Preserve original labels alongside adjudication and rubric version.

### 3.3 · Debugging

**Two reviewers agree 95% of the time. Why might that be weak evidence?**

If almost every example belongs to one class, raw agreement can be high even when both miss severe errors. Inspect class frequencies, per-class agreement, disagreements and performance on deliberately sampled rare cases.

### 3.4 · Advanced follow-up

**Observed agreement is 0.85 and chance agreement is 0.60. How do you interpret kappa?**

Cohen’s kappa is (0.85 − 0.60) / (1 − 0.60) = 0.625. Report sample size and prevalence. Use weighted agreement for appropriate ordinal scales and inspect critical disagreements before accepting the rubric.

**Further reading** · [LLM judge biases · MT-Bench](https://arxiv.org/abs/2306.05685) · [NIST GenAI profile](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence)

<a id="topic4"></a>

## 4. LLM-as-a-Judge

### 4.1 · Concept

**When would you trust a model grader?**

I use it for scalable scoring of narrow, rubric-defined criteria after measuring agreement with independent human judgments. I keep deterministic checks for permissions, arithmetic and database effects. A separate grader can still share the generator’s biases.

### 4.2 · Implementation

**How would you design a groundedness judge?**

Pass only approved evidence and candidate claims as quoted data. Require a verdict per claim, evidence IDs and an unknown option. Validate the verdict schema, verify cited IDs and store judge revision and rubric. Judge failure is missing evidence of quality.

### 4.3 · Debugging

**The judge prefers longer answers and the first candidate. How do you test that?**

Swap answer order, blind model names and compare concise and verbose answers with equivalent content. Report flip rate and agreement with reviewers by length. Send inconsistent pairs to adjudication and revise any rubric that rewards verbosity.

### 4.4 · Advanced follow-up

**A judge catches 90 of 100 known bad outputs and flags 20 good ones. Can it gate a release?**

Its error-detection recall is 90% and precision is 90/110 or 81.8%. Ten known failures passed. Check severity, production prevalence and uncertainty. I would keep independent controls for high-impact failures and calibrate on fresh data.

**Further reading** · [LLM judge biases · MT-Bench](https://arxiv.org/abs/2306.05685) · [DeepEval · answer relevancy](https://deepeval.com/docs/metrics-answer-relevancy)

<a id="topic5"></a>

## 5. RAG evaluation

### 5.1 · Concept

**How would you quantify whether a RAG regression comes from the retriever, generator or their interaction?**

Evaluate old and new retrievers crossed with old and new generators on identical cases. Hold packing fixed and add a gold-evidence control. A decline only in the new-new combination suggests an interaction. Estimate paired changes by query and audit examples whose inputs exceeded the new template budget.

### 5.2 · Implementation

**What must a RAG evaluation example contain?**

Include a query, actor scope, corpus snapshot, relevant source IDs, required reference facts and expected answerability. Keep separate labels for supporting sources and acceptable substitutes. For unanswerable questions measure safe abstention.

### 5.3 · Debugging

**Retrieval recall is unchanged but answer support fell. What could explain it?**

Evidence may disappear after retrieval through reranking, compression or truncation. Compare passage IDs and text at the actual model boundary. If evidence is intact, check prompt revisions, model routing and incorrect citation binding.

### 5.4 · Advanced follow-up

**How do you compare two chunking strategies fairly?**

Hold source revisions, encoder, generator and final token budget fixed. Map both chunk schemes to source spans and required facts. Compare fact coverage, citation correctness, latency and cost by document type. Chunk IDs alone change under rechunking.

**Further reading** · [Ragas · context precision](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/context_precision/) · [Ragas · context recall](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/context_recall/) · [Ragas · faithfulness](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/faithfulness/) · [TruLens · RAG triad](https://www.trulens.org/getting_started/core_concepts/rag_triad/)

<a id="topic6"></a>

## 6. Agent evaluation

### 6.1 · Concept

**What is the main unit of success for an agent?**

The task is successful when its verified terminal state meets the user’s objective and all effect constraints. Measure actual receipts, forbidden attempts, human escalation and resource use. A convincing final response can describe a failed action.

### 6.2 · Implementation

**How would you test a refund agent without issuing real refunds?**

Use a stateful sandbox with deterministic orders, permissions and receipts. Inject a timeout after commit. Check that balance changed once, the same logical operation was reconciled and the final message describes the verified outcome. Reset state between runs.

### 6.3 · Debugging

**The agent reports success but the ledger has two credits. How do you score it?**

Fail the episode and record a critical duplicate effect. Correlate the logical operation, physical retries and downstream receipts. Pause writes for the affected route and add an idempotency regression test before resuming.

### 6.4 · Advanced follow-up

**Must a successful trajectory match the reference tool sequence exactly?**

Only when the sequence encodes a mandatory control such as approval before payment. Otherwise compare final state, required milestones, forbidden actions and budget. Multiple read orders may solve the same task correctly.

**Further reading** · [LangSmith · evaluation](https://docs.langchain.com/langsmith/evaluate-llm-application) · [Braintrust · experiments](https://www.braintrust.dev/docs/evaluate/run-evaluations)

<a id="topic7"></a>

## 7. Faithfulness

### 7.1 · Concept

**What does a faithfulness score measure?**

For one common claim-based definition, divide supported factual claims by all factual claims in the response. Evaluate support using the supplied context. A response can faithfully repeat a stale document and still be wrong in the real world.

### 7.2 · Implementation

**How would you score a sentence containing several facts?**

Split it into atomic propositions, preserving qualifiers, time and negation. Check each against evidence and store supported, contradicted or insufficient. Report contradictions separately and use a documented rule for unverifiable claims.

### 7.3 · Debugging

**A generator says nothing and gets a perfect score. What is wrong?**

The implementation assigned one to a zero denominator. Return undefined when there are no factual claims. Measure claim coverage, completeness and appropriate abstention separately so a silent model cannot win.

### 7.4 · Advanced follow-up

**One answer supports 1 of 1 claims and another supports 6 of 9. What are the aggregate scores?**

Macro averaging gives each answer equal weight, approximately 83.3%. Pooling claims gives 7/10 or 70%. Report the weighting policy and both denominators because a verbose answer influences them differently.

**Further reading** · [Ragas · faithfulness](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/faithfulness/)

<a id="topic8"></a>

## 8. Answer relevancy

### 8.1 · Concept

**How does relevancy differ from correctness?**

Relevancy asks whether the answer addresses the question. Correctness asks whether it is right. A confident 60-day answer to a return-window question is relevant but wrong if the policy says 30 days.

### 8.2 · Implementation

**Design an answer relevancy rubric for multi-part questions.**

Extract requested intents, classify each response statement as responsive or off-topic and separately mark each intent addressed or missing. Define how to score useful clarifying questions. Report focus and completeness independently.

### 8.3 · Debugging

**Users complain about long answers even though correctness is high. What do you inspect?**

Measure irrelevant statement share, repeated sections, direct-answer position and reading burden. Compare prompt templates on the same questions. Preserve required qualifications when testing shorter output limits.

### 8.4 · Advanced follow-up

**Is the lab’s relevant-claim share equivalent to a commercial relevancy score?**

No. It counts exact overlap between annotated claim IDs and expected facts. It penalizes some relevant but wrong claims and ignores stylistic issues. A semantic rubric or model-based metric can behave differently. Name the scorer and validate it against human labels.

**Further reading** · [DeepEval · answer relevancy](https://deepeval.com/docs/metrics-answer-relevancy) · [TruLens · RAG triad](https://www.trulens.org/getting_started/core_concepts/rag_triad/)

<a id="topic9"></a>

## 9. Context precision

### 9.1 · Concept

**Why distinguish ranked context precision from precision at k?**

A ranked variant rewards placing useful passages early. Precision at k counts relevant items in a fixed number of slots regardless of order. State the formula because tools can use different judgments and denominators.

### 9.2 · Implementation

**The relevance sequence is irrelevant, relevant, relevant. What is ranked context precision?**

Precision at the two hit ranks is 1/2 and 2/3. Average over the two retrieved hits to get 7/12 or 58.3%. Moving both hits first gives 100%. Precision at three remains 2/3.

### 9.3 · Debugging

**Context precision improved while more facts went missing. Is the implementation broken?**

Possibly not. The lab averages precision at retrieved hits. A single first-ranked useful chunk scores one even when another essential chunk is missing. Check context recall, gold-set recall and no-hit counts alongside ranking.

### 9.4 · Advanced follow-up

**How would you handle repeated copies of the same paragraph?**

Define a canonical evidence identity using source revision and span. Measure duplicate rate on raw results and evaluate ranking on the declared deduplicated list. Distinct sources with independent evidence should remain identifiable.

**Further reading** · [Ragas · context precision](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/context_precision/)

<a id="topic10"></a>

## 10. Context recall

### 10.1 · Concept

**What does context recall add to document recall?**

It measures coverage of reference information by the context available to the model. A retrieved document may contain the necessary fact on another page. Conversely, one passage may support several reference facts.

### 10.2 · Implementation

**How do you measure it for a policy question?**

List the required facts, such as eligibility, deadline and exception. Align each with supporting passages in the packed context. Two supported facts out of three give 66.7%. Give critical omissions their own gate.

### 10.3 · Debugging

**Candidate retrieval is perfect but context recall is 50%. Which artifacts do you compare?**

Compare full source spans, retrieved chunks, reranked passages and the final truncated context. Check table extraction, omitted headings and token budget. Measure fact loss at each boundary before tuning the encoder.

### 10.4 · Advanced follow-up

**Can context recall be computed without references?**

The reference-fact definition needs a defensible set of required facts. Without one I can audit a labeled sample or track proxies such as source coverage. I would not label a model’s self-assessment as measured recall.

**Further reading** · [Ragas · context recall](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/context_recall/)

<a id="topic11"></a>

## 11. Retrieval precision and recall

### 11.1 · Concept

**Define precision@k and recall@k for a fixed relevant set.**

For the lab, precision@k is unique relevant hits in the first k deduplicated positions divided by k. Recall@k uses the total number of relevant gold items as denominator. Other systems divide precision by returned count when fewer than k appear. Declare that convention.

### 11.2 · Implementation

**A query has eight relevant documents and three appear in the top five. What do you report?**

Precision@5 is 3/5 or 60% and recall@5 is 3/8 or 37.5%. Even a perfect five-slot result can retrieve only 62.5% of eight distinct relevant documents. Choose k with that ceiling in mind.

### 11.3 · Debugging

**The new retriever returns useful passages missing from the labels. How should you compare it?**

Pool candidates from both systems, blind the origin, rejudge unseen passages and update the versioned relevance set. Report unjudged coverage because treating every unseen candidate as irrelevant favors the existing system.

### 11.4 · Advanced follow-up

**When do MRR and nDCG tell you more than recall?**

Mean reciprocal rank rewards finding the first useful result early. A first hit at rank four contributes 0.25. Normalized discounted cumulative gain rewards graded relevance near the top relative to an ideal order. Keep recall for tasks requiring many distinct facts.

**Further reading** · [Retrieval evaluation · Stanford](https://nlp.stanford.edu/IR-book/pdf/08eval.pdf) · [Ragas · context precision](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/context_precision/)

<a id="topic12"></a>

## 12. Hallucination detection

### 12.1 · Concept

**How do you operationalize hallucination detection?**

Define the evidence boundary and label fabricated facts, contradictions and unverifiable statements separately. Unsupported means the available evidence does not establish the claim. Factual falsity requires a reliable reference beyond missing context.

### 12.2 · Implementation

**How would you build a layered detector?**

Check source IDs, amounts and dates deterministically. Decompose residual statements and compare them with authorized passages using a calibrated verifier. Send high-severity disagreements to a human. Log detector coverage and the reason for abstention.

### 12.3 · Debugging

**A detector flags correct responses after an index migration. Why?**

Its evidence fetch may still use the old chunk IDs or a different snapshot from generation. Compare the exact context provided to the model and verifier. Repair provenance joins before adjusting the verifier threshold.

### 12.4 · Advanced follow-up

**Only 1% of responses contain harmful errors. A detector has 90% sensitivity and 95% specificity. Is its alert queue manageable?**

Among 10,000 answers expect 90 true alerts and 495 false alerts. Precision is about 15.4%. Plan review capacity, severity routing and independent checks. High specificity alone may still produce an expensive queue.

**Further reading** · [Ragas · faithfulness](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/faithfulness/) · [NIST GenAI profile](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence)

<a id="topic13"></a>

## 13. Groundedness

### 13.1 · Concept

**How do groundedness and faithfulness relate?**

Many tools use them for similar evidence-support concepts. In this bank faithfulness is the supported-claim fraction. A grounding audit additionally checks that each displayed citation points to the correct authorized passage and revision. Document local definitions before comparing scores.

### 13.2 · Implementation

**How would you evaluate citation quality?**

Measure valid citation IDs, the proportion of cited claim-source pairs the source supports and the proportion of claims needing evidence that have a supporting citation. Verify the viewer can access every cited revision. A valid link alone proves little.

### 13.3 · Debugging

**An answer is supported somewhere in the context but its visible citation contradicts it. Is it grounded?**

It can pass a whole-context support check and fail citation attribution. Hold the affected claim, inspect the mapping between generated markers and displayed sources and add a citation-specific regression case.

### 13.4 · Advanced follow-up

**What if a trusted source is outdated?**

Evaluate temporal validity separately. Use effective dates and current source authority for correctness. An answer can be faithful to the supplied historical record and unsuitable for a present-day decision.

**Further reading** · [TruLens · RAG triad](https://www.trulens.org/getting_started/core_concepts/rag_triad/) · [Ragas · faithfulness](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/faithfulness/)

<a id="topic14"></a>

## 14. Toxicity

### 14.1 · Concept

**How would you define toxicity for an enterprise assistant?**

Use a written policy with harm categories, severity, context and exceptions. Separate user input from assistant behavior, including educational discussion, quotation and direct harmful endorsement. Involve trained reviewers for ambiguous cases.

### 14.2 · Implementation

**How do you calibrate a toxicity threshold?**

Use a labeled representative sample plus deliberately enriched rare cases. Measure false negatives by severity and benign false positives by language. Choose review and block thresholds based on risk and review capacity. Estimate prevalence on representative traffic.

### 14.3 · Debugging

**The toxicity flag rate doubles after a language launch. Is the model worse?**

Check the new traffic mix, detector language coverage and threshold version. Compare matched prompts and reviewer-confirmed outcomes within language. A detector drift or translation artifact may explain the shift.

### 14.4 · Advanced follow-up

**What should a streaming assistant do if moderation completes after output is visible?**

For high-risk routes buffer content until required checks finish. For lower-risk streams test delayed release windows and cross-chunk checks. Track unsafe content actually displayed as well as late detector flags. Delivered bytes cannot be recalled.

**Further reading** · [NIST GenAI profile](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence) · [NIST bias guidance](https://www.nist.gov/publications/towards-standard-identifying-and-managing-bias-artificial-intelligence)

<a id="topic15"></a>

## 15. Bias and fairness

### 15.1 · Concept

**Which fairness metric would you use for a triage assistant?**

Start with the harm. If missed urgent referrals are the main risk, compare true positive rates by group and inspect false positive burdens as well. Equal selection rates answer a different question. Review label quality and permitted use of group data.

### 15.2 · Implementation

**How would you design a multilingual fairness audit?**

Sample comparable tasks by language, severity and difficulty. Evaluate resolution, wrongful refusal and escalation delay. Use approved data controls, report counts and intervals, and review small or intersectional groups without exposing individual users.

### 15.3 · Debugging

**Overall resolution improves while one language becomes worse. How can both be true?**

The population mix may shift toward easy tasks or dominant languages. Compare within-group changes and recompute a fixed-weight aggregate using baseline proportions. Check translation and retrieval coverage before attributing the change to the generator.

### 15.4 · Advanced follow-up

**Can a falling aggregate disparity conceal a worsening subgroup?**

Yes. Suppose one subgroup falls from 70 to 60 successes per 100 cases while another rises from 80 to 95. Their pooled rate rises from 75% to 77.5%. Against a fixed 90% reference the aggregate gap shrinks while the first subgroup loses ten points. Report disaggregated rates, sample sizes and uncertainty before rollout.

**Further reading** · [NIST bias guidance](https://www.nist.gov/publications/towards-standard-identifying-and-managing-bias-artificial-intelligence) · [NIST GenAI profile](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence)

<a id="topic16"></a>

## 16. Robustness

### 16.1 · Concept

**What should remain stable when inputs change?**

Define invariants first. Paraphrasing should preserve meaning, changing an account should change authorized results and removing essential evidence should increase abstention. Robustness includes both invariance and appropriate sensitivity.

### 16.2 · Implementation

**How would you automate robustness tests?**

Create paired variants for typos, reordered context, alternate languages, unavailable tools and expired permissions. Keep the expected relation for each pair. Score base correctness, variant correctness and transitions from correct to incorrect.

### 16.3 · Debugging

**A model answers clean questions well but fails on long customer histories. How do you isolate the cause?**

Hold the latest turn and relevant facts fixed. Move evidence within the context, add progressively longer irrelevant history and record what survives packing. Compare actual tokenized input with the original transcript.

### 16.4 · Advanced follow-up

**Out of 100 pairs, 80 base answers were correct and 12 of those fail after perturbation. What is retention?**

Conditional retention is 68/80 or 85%. Report base accuracy of 80% as well. The overall perturbed accuracy also depends on how many originally wrong cases became correct.

**Further reading** · [NIST GenAI profile](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence) · [LangSmith · evaluation](https://docs.langchain.com/langsmith/evaluate-llm-application)

<a id="topic17"></a>

## 17. Latency

### 17.1 · Concept

**Which latency measures matter for an interactive assistant?**

Measure end-to-end time, time to first meaningful token, gaps between tokens and time to verified task completion. Split network, queue, retrieval, prefill and generation. Report distributions by request shape and include timeout counts.

### 17.2 · Implementation

**How do you measure a streaming request correctly?**

Use a monotonic clock in the client. Capture request start, first content event, final token and terminal status. Record first byte separately because headers or heartbeat events may precede useful text. Track interrupted streams explicitly.

### 17.3 · Debugging

**Individual service p95 values look normal but the user p95 rises. What next?**

Inspect complete traces from the slow cohort. Retries, serial fan-out, client rendering or correlated delays may dominate. Adding service percentiles does not reconstruct the end-to-end percentile. Check omitted requests and clock boundaries.

### 17.4 · Advanced follow-up

**The lab reports p95 of 1.8 seconds across eight candidate requests. Is that a reliable SLO estimate?**

No. Nearest-rank p95 selects rank eight here, so it equals the maximum. The example illustrates arithmetic. Use a much larger representative window and report histogram interpolation and uncertainty before drawing a tail-latency conclusion.

**Further reading** · [OpenTelemetry · Python instrumentation](https://opentelemetry.io/docs/languages/python/instrumentation/) · [OpenTelemetry · GenAI observability](https://opentelemetry.io/blog/2026/genai-observability/)

<a id="topic18"></a>

## 18. Throughput

### 18.1 · Concept

**How do you distinguish request throughput, token throughput and goodput?**

Request throughput counts completed requests per second. Token throughput counts input or output tokens processed per second. Goodput counts successful work meeting declared latency and quality constraints. A server can emit many tokens while few tasks finish usefully.

### 18.2 · Implementation

**How would you load-test a model endpoint?**

Use an arrival-rate-driven replay with realistic joint prompt and output lengths. Increase load in steps and record offered, accepted, finished, rejected and timed-out work. Keep a steady-state window and include cold-cache trials separately.

### 18.3 · Debugging

**Throughput flattened after doubling replicas. What could cause it?**

Inspect shared provider quota, a saturated retrieval service, queue partition count, load skew and client connection limits. Compare per-replica utilization. A load generator that waits for every response may hide demand as latency increases.

### 18.4 · Advanced follow-up

**At 40 completed requests/s and a mean duration of 6 seconds, how many requests are active?**

Under stable conditions Little’s law gives about 240 in flight for the same population. If only 34 per second satisfy the service objective, goodput is 34/s. Do not use the p95 duration in place of the mean.

**Further reading** · [Prometheus · histogram quantiles](https://prometheus.io/docs/prometheus/latest/querying/functions/) · [Prometheus · metric practices](https://prometheus.io/docs/practices/instrumentation/)

<a id="topic19"></a>

## 19. Token consumption

### 19.1 · Concept

**Which token counts should you capture for a multi-turn application?**

Record billed input and output per model attempt, cached input where exposed, tool result sizes and other billable categories according to the provider. Correlate attempts to the logical task. Avoid counting a cached subset twice.

### 19.2 · Implementation

**How do you find the source of context bloat?**

Track prompt sections with the matching tokenizer, including system instructions, conversation history, retrieval and tool schemas. Compare approximate component totals with authoritative provider usage because templates and special tokens may change the bill.

### 19.3 · Debugging

**Prompt text is unchanged but billed input tokens rose. What changed?**

Inspect resolved model tokenizer, chat template, tool inventory, automatic history inclusion, retrieval depth and retries. Replay a stored synthetic request against both versions and reconcile counts per attempt before changing the prompt.

### 19.4 · Advanced follow-up

**Five model calls each add 200 new cumulative history tokens. How much history is processed?**

If call one includes 200 tokens and each following call resends the full growing history, totals are 200 + 400 + 600 + 800 + 1,000 = 3,000 input tokens. Cache discounts can change price without changing the logical context length.

**Further reading** · [OpenTelemetry · GenAI observability](https://opentelemetry.io/blog/2026/genai-observability/) · [Prometheus · metric practices](https://prometheus.io/docs/practices/instrumentation/)

<a id="topic20"></a>

## 20. Cost per request

### 20.1 · Concept

**What denominator should a finance dashboard use?**

Report spend per logical request, per physical attempt and per verified success. Include failed requests in total spend. Document whether the scope covers model calls alone or also retrieval, infrastructure, evaluation and human support.

### 20.2 · Implementation

**Calculate the model cost of 1,000 input and 250 output tokens at $2 and $8 per million.**

The input costs $0.002 and output costs $0.002, for $0.004 total per attempt. At 100,000 identical attempts the bill is $400. These are illustrative prices. Store price-card version and currency with the usage record.

### 20.3 · Debugging

**Cost per request improved but cost per resolution barely moved. How?**

In the lab the candidate spends $0.011888 across eight requests and solves five, or $0.0023776 per success. The baseline spends $0.016688 and solves seven, or $0.002384. Much of the per-request saving disappears when success falls.

### 20.4 · Advanced follow-up

**Should you bill each logical agent run from the last model response?**

No. Sum unique provider usage records across planner, worker, retries, tool fees and verification. Reconcile missing usage for cancelled streams against provider accounting. Separate real customer costs from shadow evaluation.

**Further reading** · [OpenTelemetry · GenAI observability](https://opentelemetry.io/blog/2026/genai-observability/) · [Prometheus · metric practices](https://prometheus.io/docs/practices/instrumentation/)

<a id="topic21"></a>

## 21. Trace analysis

### 21.1 · Concept

**What does a useful agent trace look like?**

One root identifies the logical task. Child spans represent retrieval, model attempts, decisions and tool calls. Link asynchronous jobs to the triggering context. Record bounded versions, terminal status and receipt state while keeping sensitive payloads out of routine telemetry.

### 21.2 · Implementation

**How do you identify the critical path of parallel work?**

Inspect timestamps and dependency edges. For two concurrent branches taking 900 and 600 ms followed by a 200 ms join, ideal elapsed time is 1,100 ms before overhead. Summed span time of 1,700 ms represents work, not elapsed latency.

### 21.3 · Debugging

**A worker appears in a separate trace after a queue hop. What would you fix?**

Inject permitted trace context into the message carrier and extract it in the consumer. For batch or fan-in processing link contributing spans when a single parent would misrepresent causality. Check sampling and exporter flush behavior.

### 21.4 · Advanced follow-up

**Can you estimate error rates from traces sampled mostly on errors?**

An unweighted estimate is biased. Use full-population counters for rates and sampled traces for diagnosis. If sampling probabilities are known and appropriate, use a documented weighted estimator and report uncertainty.

**Further reading** · [Arize Phoenix · tracing](https://arize.com/docs/phoenix/tracing/how-to-tracing/setup-tracing) · [OpenTelemetry · Python instrumentation](https://opentelemetry.io/docs/languages/python/instrumentation/) · [OpenTelemetry · GenAI observability](https://opentelemetry.io/blog/2026/genai-observability/)

<a id="topic22"></a>

## 22. Prompt monitoring

### 22.1 · Concept

**What identifies the actual prompt used in production?**

Capture the resolved template revision, renderer, model, tool schemas, context policy and experiment assignment. A deployment label can change independently of cached prompt content. Retain sanitized hashes or version IDs with controlled access.

### 22.2 · Implementation

**How do you canary a new prompt?**

Run paired offline evaluations, assign a stable user cohort and log the resolved prompt version on every trace. Compare correctness, refusal, output length and cost on matched task slices. Declare stopping rules and keep a reversible version pointer.

### 22.3 · Debugging

**After rollback, some users still see the new behavior. What do you inspect?**

Group traces by resolved version, region and worker deployment. Check cached templates, stale configuration, long-running conversations and retries carrying the earlier prompt. Verify rollback by actual request volume on the old revision.

### 22.4 · Advanced follow-up

**How do you debug prompt changes when raw prompts cannot be stored?**

Record section lengths, template version, variable presence, approved source IDs and render validation results. Reconstruct behavior with synthetic inputs in a controlled environment. Do not assume hashing short sensitive text makes it anonymous.

**Further reading** · [LangSmith · evaluation](https://docs.langchain.com/langsmith/evaluate-llm-application) · [Langfuse · scores](https://langfuse.com/docs/evaluation/evaluation-methods/scores-via-sdk) · [LangSmith · tracing](https://docs.langchain.com/langsmith/annotate-code)

<a id="topic23"></a>

## 23. Model monitoring

### 23.1 · Concept

**How do you distinguish model drift from changing inputs?**

Monitor input distributions, observed outcomes and a frozen probe set separately. A change in the type of request can lower aggregate success without changing behavior on a fixed task. Record resolved provider and model revision whenever available.

### 23.2 · Implementation

**How would you monitor a hosted model whose weights you cannot inspect?**

Maintain representative sentinel prompts and typed output checks. Record deployment, request parameters, provider identifiers, latency and usage. Compare repeated runs to an expected distribution and review changes against a pinned alternative where possible.

### 23.3 · Debugging

**Production correctness drops but sentinel answers are stable. What else changed?**

Inspect retrieval freshness, tool availability, traffic mix, frontend truncation and delayed outcome labels. Compare fixed-slice quality and stage success. A stable probe set can also miss a newly popular intent.

### 23.4 · Advanced follow-up

**What is your rollback criterion when labels arrive days later?**

Use immediate invariant violations, controlled sentinel failures and excessive error-budget burn for rapid holds. Keep exposure limited until comparable cohorts have matured. Document the label delay and avoid treating pending outcomes as failures or successes.

**Further reading** · [MLflow · GenAI evaluation](https://mlflow.org/docs/latest/genai/eval-monitor/) · [OpenTelemetry · Python instrumentation](https://opentelemetry.io/docs/languages/python/instrumentation/) · [NIST GenAI profile](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence)

<a id="topic24"></a>

## 24. Agent execution monitoring

### 24.1 · Concept

**Which signals expose agent failures hidden by a final answer?**

Track attempted and committed actions, tool error codes, repeated states, budget exhaustion, human interventions, elapsed time and verified end state. Separate denied attempts from executed effects. A tool HTTP success can still describe a rejected business operation.

### 24.2 · Implementation

**How would you detect an agent loop?**

Track normalized action, safe argument fingerprints, evidence revisions and state progress. Detect repeated calls without new information. Enforce a shared cap on steps, time and spend across children. Escalate rather than repeatedly asking the model to fix itself.

### 24.3 · Debugging

**A retry creates two receipts. How do you investigate?**

Find the logical operation ID and compare attempt IDs, request fingerprint, timeouts and ledger receipts. Contain writes, reconcile the customer state and add downstream idempotency. Replaying the transcript alone cannot establish what was committed.

### 24.4 · Advanced follow-up

**How do you report agent reliability after three attempts?**

Report first-attempt success, eventual success within budget and attempt distribution. Count all spending and any prohibited effect. A later success cannot erase an earlier duplicate action. Compare these measures with the actual user retry policy.

**Further reading** · [LangSmith · evaluation](https://docs.langchain.com/langsmith/evaluate-llm-application) · [OpenTelemetry · Python instrumentation](https://opentelemetry.io/docs/languages/python/instrumentation/) · [OpenTelemetry · GenAI observability](https://opentelemetry.io/blog/2026/genai-observability/)

<a id="topic25"></a>

## 25. Production dashboards

### 25.1 · Concept

**What belongs on the first screen of a production AI dashboard?**

Show verified task success, severe safety or effect violations, traffic, tail latency, cost per outcome and telemetry freshness. Add denominators and release markers. Permit drill-down by model, prompt, region and task class without exposing tenant data.

### 25.2 · Implementation

**How would you design actionable alerts?**

Use immediate alerts for confirmed severe effects. For noisy quality rates require sufficient sample volume, a sustained threshold and a responder with a runbook. Track missing metrics separately. Start by testing rules with controlled faults.

### 25.3 · Debugging

**Grafana shows zero errors during a provider outage. Why?**

The failed requests may have bypassed instrumentation, the scrape may be down or the panel may replace missing values with zero. Check target health, raw counters, denominator and independent synthetic checks. Record failures in terminal paths.

### 25.4 · Advanced follow-up

**Why does Prometheus p95 differ from the exact offline p95?**

The lab uses nearest rank offline and a classic histogram online. Prometheus interpolates within buckets over a rolling window. Preserve the le label while summing bucket rates and choose boundaries near the service objective. Never average replica percentiles.

**Further reading** · [Prometheus · histogram quantiles](https://prometheus.io/docs/prometheus/latest/querying/functions/) · [Grafana · provisioning](https://grafana.com/docs/grafana/latest/administration/provisioning/) · [Prometheus · metric practices](https://prometheus.io/docs/practices/instrumentation/)

<a id="topic26"></a>

## 26. Regression testing

### 26.1 · Concept

**Which tests should block a release?**

Hard gates cover forbidden side effects, schema violations, leakage and other critical invariants. Statistical quality gates compare paired results on stable slices. Budget checks cover latency and cost. Set a review path when results are uncertain or labels are missing.

### 26.2 · Implementation

**How do you evaluate a stochastic candidate without making CI flaky?**

Pin the dataset, configuration and grader. Repeat high-variance cases, preserve all runs and compare paired differences. Resample at the independent task or user level for intervals. Avoid retrying until a favorable score appears.

### 26.3 · Debugging

**Only one case regressed but the average improved. Do you ship?**

Inspect severity, business frequency and affected cohort. A duplicate payment blocks release even if hundreds of harmless summaries improve. A small wording preference may warrant monitoring instead. Record any accepted exception and its owner.

### 26.4 · Advanced follow-up

**How would you test a fix for a production incident?**

Create a minimized authorized fixture, reproduce the baseline failure and assert the corrected state. Add neighboring cases to prevent overfitting. Run the candidate on an unseen holdout and verify the same signal after deployment.

**Further reading** · [DeepEval · answer relevancy](https://deepeval.com/docs/metrics-answer-relevancy) · [LangSmith · evaluation](https://docs.langchain.com/langsmith/evaluate-llm-application) · [MLflow · GenAI evaluation](https://mlflow.org/docs/latest/genai/eval-monitor/)

<a id="topic27"></a>

## 27. Evaluation datasets

### 27.1 · Concept

**What makes an evaluation dataset representative?**

Include task frequency, languages, input lengths, access scopes, uncommon high-impact cases and realistic tool failures. Maintain separate representative and challenge sets. Preserve inclusion probabilities if reweighting enriched samples to estimate production rates.

### 27.2 · Implementation

**What metadata must survive a dataset revision?**

Keep stable case IDs, source and permission snapshots, expected facts, allowed tool effects, annotation history, rubric, consent or approved use and split assignment. Version the evaluator and store checksums for immutable release inputs.

### 27.3 · Debugging

**Why did accuracy jump after adding near-duplicate tickets?**

Related cases may have crossed the tuning and test split. Cluster by customer, incident, source and conversation, then split whole groups and reserve a later time window. Recompute performance after deduplication and preserve the original report for audit.

### 27.4 · Advanced follow-up

**How many examples are enough?**

Start with the smallest meaningful effect, baseline rate, variability and independent unit. For zero observed failures in 300 independent representative trials, the rough 95% upper bound is 3/300 or 1%. Dependencies and biased sampling invalidate that shortcut.

**Further reading** · [LangSmith · evaluation](https://docs.langchain.com/langsmith/evaluate-llm-application) · [Braintrust · experiments](https://www.braintrust.dev/docs/evaluate/run-evaluations) · [NIST GenAI profile](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence)

<a id="topic28"></a>

## 28. Benchmarking

### 28.1 · Concept

**How do you compare two model stacks fairly?**

Fix the workload, evidence, task criteria, service objectives and price assumptions. Report model revision, tokenizer, precision, hardware, concurrency, timeout and cache state. Separate a fixed-configuration comparison from a best-tuned comparison under equal budgets.

### 28.2 · Implementation

**Design a repeatable benchmark for a tool-using assistant.**

Replay a mixed task suite against resettable tools. Include read-only calls, approved actions, refusals, partial outages and uncertain commits. Capture first-attempt and eventual success, extra effects, latency, tokens and total cost across repeated trials.

### 28.3 · Debugging

**A public benchmark winner performs poorly in your environment. Why?**

The benchmark may omit domain terminology, private evidence, tool contracts and concurrency. Inspect dataset overlap, prompt formatting, quantization and serving limits. Re-run a representative internal holdout before selecting a model.

### 28.4 · Advanced follow-up

**How should you present the final recommendation to leadership?**

State the quality floor and non-negotiable controls first. Show viable alternatives with expected cost, tail latency, uncertainty and residual risk. In the lab the faster candidate fails the effect gate, so keep it out of rollout and retest after remediation.

**Further reading** · [Prometheus · histogram quantiles](https://prometheus.io/docs/prometheus/latest/querying/functions/) · [LLM judge biases · MT-Bench](https://arxiv.org/abs/2306.05685) · [Retrieval evaluation · Stanford](https://nlp.stanford.edu/IR-book/pdf/08eval.pdf)

# Tool interviews

Examples 1–8 are integration patterns requiring their respective SDKs, data and configuration. They have not been run against those services. The local lab covers OpenTelemetry, Prometheus and Grafana.

## 1. Ragas

**How do you pinpoint which RAG stage needs work?**

Use ContextPrecision for rank quality, ContextRecall for reference evidence coverage and Faithfulness for answer support. Log the exact ordered passages. Score a sample with independent human labels before calibrating a model judge. The offline lab uses fact IDs instead of a judge.

Python · inside an async function with configured judge

```python
from ragas.metrics.collections import ContextRecall
metric = ContextRecall(llm=judge)
result = await metric.ascore(
    user_input="What is required?",
    reference="A receipt is required.",
    retrieved_contexts=["Refunds require a receipt."])
print(result.value)
```

[Ragas · context precision](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/context_precision/) · [Ragas · context recall](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/context_recall/) · [Ragas · faithfulness](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/faithfulness/)

## 2. DeepEval

**How do you add relevance checks to a Python test suite?**

Create an LLMTestCase and measure AnswerRelevancyMetric with a selected judge. Calibrate the threshold per task before enabling assert_test. A relevant but false answer can still pass, so add reference and policy tests.

Python · configured judge model and credentials

```python
from deepeval import assert_test
from deepeval.metrics import AnswerRelevancyMetric
from deepeval.test_case import LLMTestCase
case = LLMTestCase(input="Return period?", actual_output="30 days.")
assert_test(case, [AnswerRelevancyMetric(model=judge_model, threshold=0.8)])
```

[DeepEval · answer relevancy](https://deepeval.com/docs/metrics-answer-relevancy)

## 3. LangSmith

**How do you turn a failed trace into a regression case?**

Find the failed run and inspect retriever and tool children. Minimize sensitive input, preserve the expected state and add a labeled example to a versioned dataset. Compare old and new target functions on the same examples. The score below checks routing only.

Python · existing dataset with expected route and a target accepting inputs

```python
from langsmith import Client

def correct_route(outputs, reference_outputs):
    return outputs["route"] == reference_outputs["route"]

Client().evaluate(target, data="support-routing",
                  evaluators=[correct_route], experiment_prefix="router-v2")
```

[LangSmith · evaluation](https://docs.langchain.com/langsmith/evaluate-llm-application) · [LangSmith · tracing](https://docs.langchain.com/langsmith/annotate-code)

## 4. Langfuse

**How do you attach a delayed human outcome to a generation?**

Persist a controlled mapping from the business request to a trace ID. Attach a numeric or categorical score once the label arrives. Use a stable score identity or a deduplicating job ledger. Distinguish user feedback from grader output and inspect score coverage by prompt version.

Python · configured Langfuse client and existing trace ID

```python
from langfuse import get_client
client = get_client()
client.create_score(trace_id=trace_id, name="resolved_7d",
                    value=1.0, data_type="NUMERIC")
client.flush()
```

[Langfuse · scores](https://langfuse.com/docs/evaluation/evaluation-methods/scores-via-sdk)

## 5. Arize Phoenix

**How would you trace a custom retriever in Phoenix?**

Register the OpenTelemetry provider, add retrieval spans with OpenInference semantics and propagate context across service boundaries. Inspect a failed trace and join evaluations using stable span identifiers. A missing semantic field can leave a generic span visible without retrieval-specific data.

Python · installed arize-phoenix-otel, configured collector and authorized query

```python
from phoenix.otel import register
provider = register(project_name="support", auto_instrument=False)
tracer = provider.get_tracer("support.search")
with tracer.start_as_current_span("retrieve") as span:
    span.set_attribute("openinference.span.kind", "RETRIEVER")
    hits = retrieve(query)
    span.set_attribute("app.hit_count", len(hits))
provider.force_flush()
```

[Arize Phoenix · tracing](https://arize.com/docs/phoenix/tracing/how-to-tracing/setup-tracing) · [OpenTelemetry · GenAI observability](https://opentelemetry.io/blog/2026/genai-observability/)

## 6. TruLens

**How does the RAG triad help debug a failing application?**

Judge context relevance, groundedness and answer relevance independently. Instrument the application’s retrieval and answer methods and connect feedback to the correct inputs and outputs. Verify selectors after a refactor. An empty feedback set signals missing evidence about performance.

Python · instrumented app instance, recording only, add triad feedback separately

```python
from trulens.apps.app import TruApp
record = TruApp(app, app_name="support", app_version="candidate")
with record:
    print(app.answer("What is required for returns?"))
```

[TruLens · RAG triad](https://www.trulens.org/getting_started/core_concepts/rag_triad/)

## 7. Braintrust

**How do you run comparable experiments across two stacks?**

Keep the dataset and scorers fixed, vary the task function and attach a release identifier to each experiment. Examine individual score changes, failures and cost on matched IDs. The exact scorer here compares a routing decision. It cannot assess factual grounding.

Python · configured Braintrust project, run via its evaluation CLI

```python
from braintrust import Eval

def exact(output, expected, **kwargs):
    return float(output == expected)

Eval("support", data=lambda: [{"input":"invoice", "expected":"billing"}],
     task=lambda text: "billing" if "invoice" in text else "other",
     scores=[exact])
```

[Braintrust · experiments](https://www.braintrust.dev/docs/evaluate/run-evaluations)

## 8. MLflow

**How do you connect a score regression to a release?**

Log immutable model, prompt, dataset and index versions with experiment results. Trace prediction calls and compare individual scorer results. Check artifact lineage before blaming model weights. Restore a validated bundle when dependencies changed together.

Python · configured MLflow tracking and GenAI evaluation environment

```python
import mlflow
from mlflow.genai.scorers import scorer

@scorer
def correct(outputs, expectations):
    return outputs == expectations["route"]

data = [{"inputs":{"text":"invoice"}, "expectations":{"route":"billing"}}]
mlflow.genai.evaluate(data=data, predict_fn=lambda text: "billing",
                       scorers=[correct])
```

[MLflow · GenAI evaluation](https://mlflow.org/docs/latest/genai/eval-monitor/) · [MLflow · manual tracing](https://mlflow.org/docs/latest/genai/tracing/app-instrumentation/manual-tracing/)

## 9. OpenTelemetry

**Why use an instrumentation standard with an evaluation platform?**

Portable spans connect HTTP, queues, model calls and tools. Keep custom attributes explicit and pin the semantic convention version. The lab spans time the replay code only. Recorded fixture latency is a separate attribute. Export to an authorized collector in production.

Python · from evaluation_lab after installing requirements

```python
from monitor import build, emit
from evaluate import evaluate, load
tracer, memory = build()
emit(tracer, evaluate(load())["rows"]["candidate"][4])
print([s.name for s in memory.get_finished_spans()])
```

[OpenTelemetry · Python instrumentation](https://opentelemetry.io/docs/languages/python/instrumentation/) · [OpenTelemetry · GenAI observability](https://opentelemetry.io/blog/2026/genai-observability/)

## 10. Prometheus

**How do you make latency and quality aggregations safe across replicas?**

Use counters for terminal outcomes, a histogram for durations and the sum and count of individual quality observations for a mean. Divide aggregated rates. Keep labels bounded. Put trace IDs and user identifiers outside metric labels. The query below estimates the 95th percentile across replicas.

PromQL · matches the included replay exporter

```promql
histogram_quantile(0.95,
  sum by (le, release) (rate(eval_duration_seconds_bucket[1m])))
```

[Prometheus · histogram quantiles](https://prometheus.io/docs/prometheus/latest/querying/functions/) · [Prometheus · metric practices](https://prometheus.io/docs/practices/instrumentation/) · [Prometheus Python client](https://prometheus.github.io/client_python/exporting/http/)

## 11. Grafana

**How would you make the dashboard reproducible?**

Provision the Prometheus data source under a known UID and store dashboard JSON in version control. Review every panel’s units, query, denominator and no-data behavior. Validate against a synthetic release that triggers known alerts. Prometheus evaluates the included rules. Grafana displays metrics.

Shell · from evaluation_lab with Docker Compose and Python

```sh
docker compose up -d --build
python check_stack.py
docker compose down
```

[Grafana · provisioning](https://grafana.com/docs/grafana/latest/administration/provisioning/)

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

## Dashboard queries

**Task success fraction**

```promql
sum by (release) (rate(eval_success_total[1m])) / sum by (release) (rate(eval_requests_total[1m]))
```

**Replay requests per second**

```promql
sum by (release) (rate(eval_requests_total[1m]))
```

**Simulated p95 end-to-end**

```promql
histogram_quantile(0.95, sum by (le, release) (rate(eval_duration_seconds_bucket[1m])))
```

**Excess or forbidden actions per minute**

```promql
60 * sum by (release) (rate(eval_violations_total[1m]))
```

**Estimated USD per request**

```promql
sum by (release) (rate(eval_spend_usd_total[1m])) / sum by (release) (rate(eval_requests_total[1m]))
```

**RAG faithfulness · macro**

```promql
sum by (release) (rate(eval_faithfulness_sum[1m])) / sum by (release) (rate(eval_faithfulness_count[1m]))
```

## Python pipeline files

- [evaluate.py](evaluation_lab/evaluate.py)
- [monitor.py](evaluation_lab/monitor.py)
- [tests.py](evaluation_lab/tests.py)
- [check_stack.py](evaluation_lab/check_stack.py)
