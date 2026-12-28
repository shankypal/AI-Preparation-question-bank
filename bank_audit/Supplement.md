# Additional interview rounds

Use the original IDs with question_index.csv. References point to related questions in the original lesson, including adjacent material where coverage was missing. Each round has an answer and a second task for a stronger candidate. See worked.md for five numerical or implementation drills.

## 1.1 · Learning paradigms

**Original lesson references** L1.1 L1.3

**Which learning method should route suspected fraud?**

Use rules for mandatory constraints, heuristic search for candidate actions, classification for probability, regression for loss and clustering for new patterns. A vector of features times a weight vector gives a score. Compare expected conditional loss of each action. A rare large loss raises variance, so report uncertainty and delay autonomous decisions until feedback supports them.

**Follow-up task** Compute expected loss for two actions and identify when sequential rewards justify control.

## 1.2 · Statistical learning

**Original lesson references** L1.4 L1.5 L1.6

**How would you compare classical models for rare escalations?**

Fit preprocessing only inside time- and account-safe folds. Linear regression predicts an amount, logistic regression a class probability. Trees learn thresholds, boosting adds corrections, PCA retains variance and k-means finds clusters. Compare a regularized baseline with boosted trees on average precision, reliability bins and loss at the chosen threshold. Keep the test period untouched.

**Follow-up task** Show PR and calibration evidence and explain why PCA can discard a rare predictive direction.

### T1 · scikit-learn, pandas, XGBoost

**A notebook classifier gains 12 points after feature joins. How do you challenge it?**

Check pandas joins for duplicate IDs and timestamps after the decision. Fit encoders within a scikit-learn Pipeline only on training folds. Compare logistic regression with XGBoost on the same held-out accounts. Preserve an untouched future period. A gain that disappears after enforcing point-in-time availability was leakage.

## 1.3 · Neural training

**Original lesson references** L2.2 L2.3 L2.5

**How would you diagnose an unstable neural classifier?**

Use an MLP for fixed features, convolution for local patterns and recurrent state for sequences. Backpropagate cross-entropy through activations and normalization. First overfit a tiny clean batch with dropout off. Inspect targets and finite gradients, then compare AdamW schedules and clip excessive gradient norms before updates. Restore dropout for generalization tests.

**Follow-up task** Name the first nonfinite tensor and compare train and validation curves.

### T2 · TensorFlow/Keras, PyTorch, Jupyter

**A Keras port diverges from a PyTorch classifier in a notebook. Where do you start?**

Restart Jupyter and replay cells in a clean process. Compare a single batch, channel order, dtype, training versus evaluation mode, dropout, reduction and whether the loss expects logits. Match one update with fixed weights before comparing learning curves. Save the batch and both outputs for CI.

## 1.4 · Decision systems

**Original lesson references** L1.3 O36.3

**How would you evaluate an adaptive review policy?**

Model state, action, transition and reward as an MDP. Value estimates expected discounted future reward. A myopic rule misses tomorrow’s queue costs. Log assignment probabilities and mature outcomes. Evaluate a fixed threshold against the candidate on overlapping support, with bounded approved exploration where safe. Abstain outside support and report selection bias.

**Follow-up task** Explain why replay cannot value actions never observed under the old policy.

## 1.5 · Architecture and production scenario

**Original lesson references** L1.5 O36.3

**A fraud classifier gains accuracy while losses rise. Roll back?**

Join prediction-time features to mature labels, replay the identical feature transformation and compare cohort loss. At $100 per miss and $2 per false alarm, reducing misses from ten to six at 80 extra alarms saves $240. Use the business cost matrix and uncertainty to choose a threshold. Roll back on confirmed adverse loss or a safety breach.

**Follow-up task** Produce a cohort threshold table, decision owner and rollback condition.

## 2.1 · Generative objectives

**Original lesson references** L1.1 L9.1 L10.2 L14.2

**What changes when a classifier becomes a text generator?**

A discriminative classifier estimates a label conditional on input. A causal generator factors sequence likelihood into next-token conditionals. Pretraining learns prediction, instruction tuning and preference training shape responses, and examples in context change conditioning without updating weights. Project the last hidden vector to logits, normalize with stable softmax, select a token and stop on EOS or a limit.

**Follow-up task** Trace a numerical softmax step and distinguish EOS from truncation.

## 2.2 · Decoding and contracts

**Original lesson references** L15.1 L16.1 L17.3 L23.1

**How would you select decoding for structured extraction?**

Greedy takes a local maximum. Beam keeps several continuations. Positive temperature rescales logits, top-k limits count and nucleus sampling limits cumulative mass. Run paired repetitions at the same token ceiling. Record invalid, truncated, refused and correct fields separately. Compare diversity for creative work and total cost per accepted record for extraction.

**Follow-up task** Name a stopping rule and report all failed attempts in the denominator.

## 2.3 · Multimodal generation

**Original lesson references** L19.1 L20.1 L20.2 J9.5

**When would a multimodal pipeline outperform text extraction?**

A VAE learns a regularized latent distribution, a GAN trains a generator against a discriminator and diffusion learns iterative denoising. A vision-language model instead aligns visual features with language. Compare image and OCR inputs on the same damaged scans. For speech compare streaming ASR with corrected transcripts, then measure synthesis onset separately.

**Follow-up task** Report field accuracy by noise level, recognition errors and first playable audio.

### T3 · Diffusers, model cards

**How should two diffusion pipelines be benchmarked before launch?**

Check the model card for license, limitations and intended inputs. Freeze scheduler, resolution, prompt set and seed set where supported. Vary denoising steps at fixed hardware and report human preference, latency, memory and unsafe failure rates. Same seed need not imply pixel parity across runtimes.

## 2.4 · Model selection

**Original lesson references** L9.3 L18.1 L21.1

**How much is a slower reasoning route worth?**

A sparse MoE activates selected experts, yet all weights still need placement. Compare the small distilled model and stronger route on shifted as well as normal cases. A move from 84% to 87% success at two extra seconds buys 1.5 percentage points per second. Inspect license, residency, latency tail and confidence before enabling escalation.

**Follow-up task** State when the higher score still loses on cost or policy.

## 2.5 · Architecture and production scenario

**Original lesson references** L18.1 B49 J2.5

**How do you deploy an invoice router across two model families?**

Run both families on the same labeled fields. Verify value, currency and source span. Reject invented values even when the JSON parses. Sweep the confidence threshold and plot accepted fraction versus error among accepted fields. Route low-confidence cases to a stronger approved model or manual review. Pin revisions and monitor truncation and spend per correct field.

**Follow-up task** Give coverage, conditional error and abstention counts for two thresholds.

## 3.1 · Text representation

**Original lesson references** L7.3 L7.4

**How do you compare multilingual tokenizers without losing source positions?**

Keep original text and a normalized-to-source alignment map. NFC can merge code points. Use character n-grams with TF-IDF as a lexical baseline. BPE applies merges, WordPiece usually uses longest matching and unigram segmentation scores paths. Compare subwords per character, unknowns and special-token offsets on accented and non-Latin inputs.

**Follow-up task** Round-trip a decomposed accent and test character versus UTF-8 byte offsets.

### T4 · spaCy, SentencePiece, tiktoken

**Why does an entity move after an encoder change?**

spaCy spans refer to text boundaries while SentencePiece may normalize input and tiktoken counts depend on the selected encoding. Keep original offsets and round-trip source substrings. Test decomposed accents and multi-byte characters. Compare a tokenizer viewer with actual serialized model input before trusting its counts.

## 3.2 · Transformer blocks

**Original lesson references** L3.2 L5.2 L5.4

**How do you test a decoder block beyond shape checks?**

Split projections into batch, heads, sequence and head width. Scale query-key products by the square root of head width, combine padding and causal visibility, normalize and multiply values. Apply the residual and feed-forward blocks. LayerNorm centers values, RMSNorm scales by root mean square without centering. Perturb only a later token and verify earlier logits stay fixed with dropout disabled.

**Follow-up task** Demonstrate a masking test, including a deliberately broken control.

## 3.3 · Architecture families

**Original lesson references** L2.4 L4.1 L4.2

**How do you select a transformer for extracting invoice entities?**

Compare a bidirectional masked encoder with token labels against causal structured generation. A sequence-to-sequence decoder cross-attends to encoder representations for transformations such as translation or summarization. Pooling loses exact offsets. For tagging, count a match only when class and both boundaries match. Two hits among three predictions and five gold spans give F1 of 0.5.

**Follow-up task** Handle split entities and report micro F1 and per-layout failures.

## 3.4 · Long sequences

**Original lesson references** L6.2 L6.3 L5.3 L3.7 D12.1

**How do position and memory mechanisms interact?**

Sinusoids supply fixed positions, RoPE rotates queries and keys, relative bias modifies pair scores. Sliding windows bound visible history. FlashAttention reduces memory traffic while GQA shares KV heads. Hybrid state-space layers update recurrent state instead of retaining full token KV. Sum KV only over attention layers and add recurrent state separately.

**Follow-up task** Derive 2 × layers × KV heads × width × tokens × bytes and check allocator overhead.

## 3.5 · Architecture and production scenario

**Original lesson references** L3.5 L6.5 L17.1

**A decoder works alone but changes when batched. Where do you look?**

Compare actual token IDs, chat template and position limits. Check padding visibility and selection of the last real token. Run deterministic single and mixed batches, with and without cache. Profile tokenizer time, prompt prefill peak memory and incremental decode growth separately. Record tolerances for floating-point differences.

**Follow-up task** Show a prefix invariance test and a memory trace by phase.

### T5 · PyTorch profiler, attention visualizers

**An attention heat map looks correct. Can the model still use future data?**

Yes. A visualization covers selected tensors and heads. Perturb a suffix, compare earlier logits and profile CPU tokenization, attention kernels, cache allocations and decode steps separately. Run profiling outside throughput measurements because instrumentation can change timing.

## 4.1 · Instruction design

**Original lesson references** P2.1 P2.3 P4.1 P20.1

**Which examples belong in a production extraction prompt?**

Keep instructions, user content and output contract separate. Compare zero-shot, a clean demonstration and a balanced set containing missing fields and counterexamples. Version the prompt and render fixtures under the target provider. Measure false fills separately from omissions.

**Follow-up task** Provide one ambiguous negative and a held-out acceptance rule.

### T6 · Jinja2, JSON Schema

**How do you protect a prompt template against missing fields and unexpected output?**

Treat templates as trusted code and user strings as values. Configure StrictUndefined for required variables. Serialize evidence with a real encoder and constrain response shape using JSON Schema. Verify cross-field relationships outside the schema. Test missing input, delimiter text and a valid but ungrounded record.

## 4.2 · Output control

**Original lesson references** P14.2 P14.4 B50

**What if a typed response says a refund exceeds the original payment?**

Validate the schema and enum before comparing amount, currency and order ownership against authoritative state. Handle refusal as a separate outcome. Retry a formatting error within a fixed budget. Route material contradictions for review and never let repair grant permission.

**Follow-up task** Test malformed, refused, unauthorized and internally inconsistent cases.

## 4.3 · Context assembly

**Original lesson references** P25.2 P28.2 P28.6 B52

**How would you separate position effects from truncation?**

Reserve answer space and trusted constraints. Deduplicate, then randomize an identical evidence block across early, middle and late positions while holding total tokens constant. Repeat at several output reserves. Log whether the decisive span actually survived. Estimate omission rate conditional on visibility.

**Follow-up task** Compare at least two reserves and distinguish packing loss from reading failure.

## 4.4 · Prompt optimization

**Original lesson references** P18.2 P18.3 K11.3

**How do you attribute a DSPy improvement to example quality?**

Freeze the model, grader and held-out split. Cross relevant versus random examples with short versus long budgets. Match structure within each length and randomize order. Compare paired quality and token cost. Repeat with another backend and measure warm prefix reuse separately from model quality.

**Follow-up task** Show the interaction between example quality and length and prevent test contamination.

## 4.5 · Architecture and production scenario

**Original lesson references** P20.4 P27.2 P28.4 S2.5

**How would you recover an early instruction that disappears on turn 30?**

Persist confirmed constraints with source, version, permission and expiry. Resolve conflicts against current user intent before compression. Log a redacted section budget and template digest. Replay omission, conflicting evidence and malicious document cases across releases. Revert the complete template and memory policy if needed.

**Follow-up task** Show the winning constraint and a denied untrusted action in a replay.

## 5.1 · Grounded generation

**Original lesson references** R1.1 R10.1 J1.12

**What would you require before adding dense retrieval?**

Build a scoped BM25 baseline, save the ordered source revision and span IDs and label answerable and unanswerable cases. Trace every generated citation to a permitted passage and check entailment independently of link validity. Compare alternatives on identical evidence budgets.

**Follow-up task** Demonstrate one correct abstention and one misleading but valid link.

## 5.2 · Ingestion

**Original lesson references** R3.1 R4.1 R16.1 J2.2

**How do you test a chunker on multi-page pricing tables?**

Preserve page coordinates and stable row IDs from layout parsing. Compare fixed overlap, recursive headings and semantic boundaries on a frozen set. For parent-child retrieval search narrow rows and expand to include the applicable header. Measure complete row-plus-unit coverage per thousand packed tokens.

**Follow-up task** Produce a case where a larger overlapping chunk still misses the header.

### T7 · Docling, Tesseract

**How do you compare two document parsers without hiding OCR errors behind the LLM?**

Use Docling for structure and a Tesseract OCR baseline on the same rasterized scans. Score reading order, word accuracy, retained table headers and exact field coordinates before generation. Preserve originals and route uncertain numeric fields to review. A native text PDF is a separate evaluation slice.

## 5.3 · Retrieval pipelines

**Original lesson references** R11.1 R13.1 R14.1 E5.1

**A rewrite helps recall but hurts answers. How do you isolate the cause?**

Preserve entity filters across original, expanded and HyDE queries. Fuse sparse and dense ranks, then inspect hits before and after cross-encoding and packing. Feed the generator verified evidence last. If it succeeds, quantify which stage first lost the gold clause. Keep hypothetical text out of cited evidence.

**Follow-up task** Name the stage, intervention and a matched regression case.

## 5.4 · Adaptive retrieval

**Original lesson references** R20.1 R20.5 R22.1 R21.1

**How would you budget GraphRAG against flat and visual search?**

Split queries into direct facts, multi-hop relationships and charts. Match generation tokens, permitted sources and latency targets. Compare flat hybrid search, traversed links and hierarchy summaries. For scans compare OCR against ColPali or ColQwen page retrieval. Permit one corrective fetch on weak evidence. Measure path support, stale sources and cost including graph builds.

**Follow-up task** Report where visual or graph retrieval loses and how conflicting authorities are resolved.

### T8 · Neo4j, ColPali, ColQwen

**When would you use graph traversal and visual search together?**

Use an authorized graph to locate the related contract and effective amendment, then retrieve chart-bearing pages using a visual late-interaction representation. Require a path and visible page span for a claim. Compare against flat OCR search at equal cost. Stop traversal on inaccessible edges and evaluate stale entity links separately.

## 5.5 · Architecture and production scenario

**Original lesson references** R30.1 J1.6 J1.12

**How do you prove the new handbook is live?**

Capture source watermark, chunk revision, access epoch, index alias and cited span. Commit activation only after manifest and tombstone reconciliation. Reject retired revisions at read time. Replay an old write after deletion and hit a warm response cache. Neither request may expose the retired clause.

**Follow-up task** Provide a trace before and after the stale write.

## 6.1 · Vector semantics

**Original lesson references** R6.2 R7.1 B38

**When do cosine and Euclidean rankings agree?**

Sparse vectors encode weighted terms. Dense encoders pool contextual representations into fixed-width vectors. On unit vectors squared Euclidean distance is twice one minus cosine. Dot product also equals cosine there. With query (1,0), vector (2,2) beats (1,0) by raw dot product but loses on cosine. Reject zero norms explicitly.

**Follow-up task** Calculate both rankings and state the index metric contract.

## 6.2 · Embedding quality

**Original lesson references** R5.2 R5.4 J1.10

**How would you tune a bilingual bi-encoder?**

Encode query and passage separately with the checkpoint’s expected role prefixes. Contrast positives with reviewed near misses. A translated equivalent may be a false negative, so pool multilingual judgments. Split by underlying document family and report recall per language, macro recall and latency before domain adaptation.

**Follow-up task** Demonstrate a false negative and a language-specific regression threshold.

## 6.3 · Approximate search

**Original lesson references** R6.5 R29.2 R29.3 R29.9

**How do you choose HNSW versus IVF-PQ under a 40 ms p95 ceiling?**

Compute exact neighbors on the same filtered snapshot. Sweep graph search breadth and connectivity or IVF probes and quantization. Compare overlap with exact results at k separately from judged relevance. Reject settings above the latency ceiling under realistic concurrency and choose the best remaining memory and recall trade-off.

**Follow-up task** Keep a tie policy and report recall by filter selectivity.

### T9 · hnswlib, FAISS

**How do you tune a local approximate index under an update-heavy workload?**

Keep a frozen exact FAISS reference and compare hnswlib graph degree and construction effort separately from search breadth. Measure resident memory, build time, recall and p95 at matched metric and k. Use a tested synchronization or snapshot strategy for concurrent mutation. A static benchmark cannot prove update safety.

## 6.4 · Distributed indexes

**Original lesson references** R13.3 R29.4 K29.5

**When should a token-level index replace single-vector search?**

ColBERT-style MaxSim takes each query token’s best document token similarity and sums those maxima. For 1M documents × 100 tokens × 128 dimensions, raw fp16 uses 25.6 GB. Compare scalar compression or disk-backed reranking. During writes measure compaction stalls, hot shards, replica lag and filtered recall at fixed snapshot watermarks.

**Follow-up task** Compare RAM, p95 and stale reads during simultaneous updates.

## 6.5 · Architecture and production scenario

**Original lesson references** R5.4 B40 J1.4

**What should a production index manifest enforce?**

Bind encoder revision, normalization, metric, dimension and namespace. Dual-write with source revision checks, backfill a snapshot and replay deletes. Shadow each reader with its own encoder. Check cross-tenant isolation, freshness and judged recall before switching the complete pair. Preserve reverse replay for rollback.

**Follow-up task** Simulate a stale backfill racing a deletion.

## 7.1 · Agency boundaries

**Original lesson references** A1.1 A4.1 B43

**How would you justify a model-directed agent to a reviewer?**

Freeze the task set and tools. Compare a fixed chain, a conditional router and a bounded observe-act loop. Count verified resolutions, forbidden proposals, time and paid attempts. A fixed flow wins when actions are known and equally effective. A model route earns its cost on ambiguous tasks requiring new observations.

**Follow-up task** Show where a deterministic branch solves the same task more cheaply.

## 7.2 · Tools and state

**Original lesson references** A10.2 A15.1 B44 B54

**How should a resumed agent handle deleted memory and expired approvals?**

Distinguish transient conversation, event history and inferred preferences. Persist typed state and consent references. On resume re-read deletion markers and current authority. Require a fresh approval if arguments or validity changed. Reconcile a prior receipt before any retry. Never restore permissions from an old model transcript.

**Follow-up task** Replay a checkpoint after deletion and show a blocked stale approval.

## 7.3 · Planning and coordination

**Original lesson references** A5.1 A17.1 A19.1 J3.13

**When is a supervisor worth its extra model call?**

Compare a ReAct loop, a planner with parallel workers and a verifier that reads independent evidence. Use peer handoffs for transitions in responsibility. Merge evidence by stable ID and replan only if new information is needed. Hold total spend constant and inspect conflicting conclusions and handoff losses.

**Follow-up task** Compare completion, cost and coordination errors on identical briefs.

## 7.4 · Reliable autonomy

**Original lesson references** A23.2 B44 J11.2

**What happens if payment succeeds just before the worker crashes?**

Persist intent and a stable operation ID first. Record model choices as activity results. After restart query the receipt before attempting another write. Stop when status is unknown and reconciliation is unavailable. Bound steps, deadlines and shared budget. Compensation needs separate authority and a receipt.

**Follow-up task** Inject the crash after external commit and prove the balance changed once.

### T10 · Temporal, sandbox runtimes

**When should a browser action be replaced with a connector?**

Prefer a structured connector with scoped authorization and idempotent receipts. If UI work is unavoidable, isolate the browser, restrict destinations, authorize the exact action and verify the resulting object independently. In Temporal keep browser I/O in an activity. A retry must reconcile an earlier commit before acting.

## 7.5 · Architecture and production scenario

**Original lesson references** S9.5 J3.7 A23.2

**How would you handle cancellation while a browser agent submits a refund?**

Prefer a scoped structured API when available. For UI-only systems isolate the browser, bind the approved merchant and amount, restrict destinations and stop new actions on cancellation. Record redacted state transitions and verify the actual receipt. A changed screenshot or cancelled session cannot reverse a committed refund.

**Follow-up task** Reconcile a late receipt and prove cancellation prevented fresh actions.

## 8.1 · Protocol boundaries

**Original lesson references** M1.1 M23.1 M22.1

**How would two departments delegate an evidence review?**

The host creates an MCP client to read a scoped source from a server. The delegator uses a validated Agent Card to identify the remote agent’s review skill. Send an authorized evidence reference using the agreed A2A binding and retain task identity only when a task is returned.

**Follow-up task** Identify the two separate authorization decisions and evidence owner.

## 8.2 · MCP integration

**Original lesson references** M6.1 M6.2 M8.1 B47

**How should a host test read-only MCP across two profiles?**

For 2026-07-28 send version and capabilities per request. Discovery can use server/discover. For 2025-11-25 use initialize followed by notifications/initialized. Test tool input validation and resource authorization under the chosen stdio or Streamable HTTP transport. A prompt template is distinct from a tool result.

**Follow-up task** Test an unsupported version and a denied resource without replaying effects.

### T11 · MCP Python SDK, FastMCP, MCP Inspector

**Two packages both expose decorators. Are they interchangeable?**

Check the installed distribution and import path. The separately distributed FastMCP library and the official SDK follow independent version schedules. Use MCP Inspector or a fixture client to compare wire revision, declared input schema, structured result and error behavior. A matching decorator name proves no protocol compatibility.

## 8.3 · A2A lifecycle

**Original lesson references** M23.2 M23.4 M29.2

**How do you recover an A2A review after a disconnect?**

Persist the remote endpoint, tenant, task and context IDs. Keep partial artifacts separate by ID. Resume with authoritative task status and supported updates. Respond to input requests only under current policy. Reconcile duplicated notifications before presenting a completed artifact. A direct message response may need no task polling.

**Follow-up task** Demonstrate recovery with missing events and a repeated callback.

## 8.4 · Interoperability

**Original lesson references** M28.1 M29.3 M29.4

**Which negative contract cases belong in the integration suite?**

Pin supported versions, bindings and required extensions. Validate discovery destinations and reauthorize the actor for the downstream resource. Test a missing capability, expired grant, unapproved callback, wrong tenant and duplicate delivery. Poll the authoritative task when a notification conflicts with stored state.

**Follow-up task** Specify expected rejection and prove zero downstream effects for each denial.

### T12 · A2A SDKs, gRPC

**Can an HTTP-only client use every skill advertised by a gRPC service?**

A skill describes a capability. The client still needs a mutually supported interface and protocol profile with compatible authorization. Verify the Agent Card, negotiate a supported binding or use an approved adapter. Test an immediate message and a long-running task including cancellation and authorized artifact retrieval.

## 8.5 · Architecture and production scenario

**Original lesson references** M22.1 M29.4 M30.4

**How would you design the dual-protocol recovery sequence?**

A worker reads approved evidence over MCP. The remote reviewer returns an A2A task. Save the task before streaming. If the stream breaks, reconcile status before resubmitting. A cancellation is a request until confirmed. Verify artifact authorization even when a completion wins the race. Keep application receipts outside transport state.

**Follow-up task** Draw the sequence and test reconnect, duplicate terminal notifications and denied artifact reads.

## 9.1 · Adaptation choices

**Original lesson references** F2.1 F2.2 F20.1

**Which failures need a weight update?**

Start with the untuned baseline. Try clearer prompting for ambiguous requirements, retrieval for changing facts, continued pretraining for broad domain language and supervised tuning for repeated behavioral errors. Confirm rights and purpose for every training source. Compare on the same held-out failures before funding a training run.

**Follow-up task** Classify four observed failures and describe a cheaper intervention for each.

## 9.2 · Training data

**Original lesson references** F3.2 F20.5 F21.1

**How would you validate response-only SFT on packed chats?**

Apply the actual chat template and inspect decoded labels. Ignore prompt and padding positions with the trainer’s ignore index. Check causal shifting exactly once and isolate packed examples as required. Deduplicate by source before splitting and review synthetic answers against evidence. Overfit a tiny batch before scaling.

**Follow-up task** Show nonempty assistant targets, no accidental cross-example leakage and an untouched evaluation split.

## 9.3 · Efficient tuning

**Original lesson references** F8.1 F9.1 F25.2 F26.2

**How do you size a QLoRA experiment without overstating savings?**

A rank r update adds r times the sum of projection input and output widths. Standard LoRA scales by alpha divided by r. QLoRA keeps a quantized frozen base. Profile peak allocated and reserved memory at a fixed sequence length. Accumulation limits microbatch size, checkpointing trades compute for activations and FSDP or ZeRO distributes state.

**Follow-up task** Compare target modules and base versus adapter quality on the same evaluation.

### T13 · Weights & Biases, Axolotl, Accelerate

**Two adapter runs use the same rank but consume different memory. What do you log?**

Record resolved Axolotl configuration, distributed launch settings, base revision, target layers, sequence length distribution, packing and precision. Use Weights & Biases or equivalent tracking for peaks and step timing without raw private examples. Compare actual trainable count, optimizer state and activation peaks.

## 9.4 · Alignment and compression

**Original lesson references** F5.2 F6.1 F7.1 F24.2

**When would you try GRPO over PPO or DPO?**

PPO commonly estimates advantages with a trained critic. DPO trains directly from preference pairs against a reference. GRPO samples a group for each prompt and derives relative advantages from rewards, often without a separate critic. Equal rewards provide no group ranking signal. Audit verifier exploits, diversity and held-out safety. Benchmark quantized variants independently from alignment.

**Follow-up task** Calculate centered rewards for a group and isolate the effects of GPTQ or AWQ, pruning and distillation.

## 9.5 · Architecture and production scenario

**Original lesson references** F9.5 F24.4 F27.2

**How do you isolate a factual regression after tuning?**

Compare the frozen base, attached adapter, merged weights and quantized build using the same tokenizer and supplied evidence. Score tone, exact facts, refusals and general capabilities independently. A change only after merge suggests conversion or precision issues. Restore the last complete bundle on a critical regression.

**Follow-up task** Record base hash, adapter hash, tokenizer, merge settings and matched slice changes.

## 10.1 · Asset lifecycle

**Original lesson references** O3.2 O6.2 O8.1

**What is the smallest reproducible release record?**

Capture code commit, locked environment, model and tokenizer revisions, template digest, feature schema and snapshot, retriever, index, decoding settings, tool contracts, approvals and owner. A release ID resolves an immutable manifest. Replay synthetic equivalents or approved retained evidence. Provider nondeterminism can prevent byte-identical outputs.

**Follow-up task** Demonstrate a configuration diff and explain which historical values cannot be reconstructed.

## 10.2 · Pipeline automation

**Original lesson references** O2.3 O35.2 O8.2

**How would you prevent a feature-store time leak?**

For a decision at t require event time and availability time no later than t. Select the newest eligible revision per entity. Feast-style historical joins need an availability policy for late backfills. Enforce schema, nullability and freshness contracts before training. In CI inject a future correction and a missing feature, then fail on retrieval or contract regression.

**Follow-up task** Show an as-of query and a test where late ingestion changes the wrong join.

### T14 · Airflow, Dagster, Kubeflow

**Which scheduler owns retraining after a corpus refresh?**

Airflow fits dependency-based scheduled tasks. Dagster can express data assets and freshness. Kubeflow Pipelines suits containerized ML steps on Kubernetes. Choose one authoritative run identity, persist input versions and make partition writes idempotent. Reprocess the same partition twice and check for a single artifact promotion.

### T15 · Feast, DVC, lakeFS

**Why is a versioned training snapshot insufficient for feature parity?**

DVC or lakeFS can identify the training data revision. A feature store such as Feast links historical retrieval and online features. An event timestamp alone misses late corrections. Compare feature availability time, source revision and transform version for a sampled historical prediction. Refuse backfills that import future knowledge.

## 10.3 · Release engineering

**Original lesson references** O3.5 O39.1 O40.5

**How would you retire a model endpoint while serving traffic?**

Use a compatibility matrix for templates, tokenizer, tool schema and embedding index. Shadow with writes disabled. Canary a cohort, then switch a blue-green pointer to the reviewed manifest. Keep the prior manifest runnable and replay mutations into both stores until rollback expires. Verify the actual resolved versions after a rollback.

**Follow-up task** Specify the point after which a retired provider requires a different recovery plan.

### T16 · Argo CD, Helm

**Why does the cluster revert a manual emergency rollback?**

A reconciliation controller can restore the declared Git state. Correct the desired manifest, pin image and model artifacts, render Helm values and confirm the live workload reflects the approved revision. An emergency pause needs an owner, expiration and reconciliation plan. Inspect both image digest and served model ID.

## 10.4 · Continuous improvement

**Original lesson references** O36.5 O37.4 O3.3

**Which drift should trigger a refresh and which should trigger training?**

Covariate shift changes the input distribution. Concept drift changes the conditional target. Behavior drift can arise from provider or prompt changes on fixed probes. Reweight comparable slices and wait for labels to mature. Refresh stale retrieval sources before retraining. Compare challenger and champion on independent feedback quarantined from self-labels.

**Follow-up task** Tie escalation to a measured error budget and specify what would disprove the drift hypothesis.

## 10.5 · Architecture and production scenario

**Original lesson references** O35.3 O34.1 O36.2 O40.4

**How would you investigate a silent upstream update?**

Compare resolved provider metadata with a fixed sentinel cohort, rule out grader and corpus changes and bound traffic through a feature flag. The incident lead owns rollback and cost ceilings. Promote only verified signed manifests between environments. After reversal confirm both served revisions and user outcomes, then save the release diff.

**Follow-up task** Show a failure timeline, owner, recovery evidence and next prevention test.

## 11.1 · Python foundations

**Original lesson references** B7 B9 B13 B17

**How can a document iterator release its handle on early exit?**

Use a typed iterator within a context manager whose finally block closes the underlying stream. Inject an opener for testing and wrap parsing errors with document location. A decorator must preserve the generator lifetime. A shared mutable default can retain another request’s state.

**Follow-up task** Break after the first record and assert cleanup on normal and exceptional paths.

## 11.2 · API engineering

**Original lesson references** B29 B31 B34 B58

**How do you make streamed events resumable without repeating a write?**

Authorize the stream and cursor. Emit typed SSE events with sequence IDs, persist the terminal outcome and reauthorize reconnects. For bidirectional traffic use WebSockets. Propagate cancellation through the async iterator and close the provider in finally. A replay cursor cannot prove a remote write failed.

**Follow-up task** Disconnect mid-event and verify provider cleanup, replay order and one terminal state.

## 11.3 · Concurrency and persistence

**Original lesson references** B19 B21 B23 B62

**How do you process 100,000 embeddings with bounded memory?**

Feed a bounded queue consumed by a fixed TaskGroup. Align a semaphore with connection pool limits. On a conventional GIL-enabled CPython build threads help blocking I/O, processes suit Python CPU loops and native kernels may release the GIL. Use one SQLAlchemy AsyncSession per concurrent task. Commit before acknowledging and quarantine poison batches.

**Follow-up task** Demonstrate queue high-water mark, cancellation and a restart after a partial commit.

### T17 · SQLAlchemy, Celery

**A Celery job performs work twice after losing its database connection. How do you respond?**

Give each task a fresh transaction scope, avoid sharing an AsyncSession across concurrent coroutines and make the business key unique. Confirm the external receipt before retrying uncertain writes. Test a crash between commit and acknowledgment. Broker retry settings alone do not coordinate the remote system.

## 11.4 · Resilient services

**Original lesson references** B8 B22 S30.5

**How would you combine a breaker with per-tenant bulkheads?**

Use separate concurrency budgets and bounded queues for traffic classes. Reject before the deadline, apply jitter only to safe retries and open the breaker on sustained failure. Admit limited half-open probes. Coalesce equivalent cache fills within a trust boundary. Persist writes and outbox events in one transaction.

**Follow-up task** Inject a slow dependency, count rejected work and show a healthy tenant retains capacity.

## 11.5 · Architecture and production scenario

**Original lesson references** B28 B32 B58

**Why can a FastAPI stream stall with CPU below 10%?**

Measure event-loop lag, executor saturation, provider socket acquisition, queue occupancy and blocked sends separately. Vary downstream delay while holding producer rate fixed. A rising queue and stable loop lag suggests backpressure. Inject a slow client and a healthy control, apply a bounded send deadline and check cleanup during shutdown.

**Follow-up task** Produce a two-cohort concurrency test and show the service rejects overload without leaking tasks.

### T18 · pytest, Ruff, mypy, uv

**Which checks belong in the Python upgrade pipeline?**

Use uv to resolve and lock an environment for each target interpreter. Run Ruff for lint rules, mypy for interface drift and pytest for behavioral contracts. Mock provider responses separately from integration tests. Test cancellation and concurrent access because static checks do not establish ordering or cleanup.

## 12.1 · Stack selection

**Original lesson references** K16.3 K23.3 B35

**How do you compare a local pipeline, a native SDK and a gateway?**

Pin a hub revision and tokenizer. Compare a local PyTorch or JAX inference path against the serialized provider request and gateway translation. Capture finish state, usage and tool items in addition to text. Validate dtype, template and shape when exporting to ONNX Runtime. Compare useful outcomes before benchmarking speed.

**Follow-up task** Save a sanitized request and response pair including a non-text completion.

### T19 · JAX, Hugging Face Hub, ONNX Runtime

**A converted encoder is faster but retrieval quality drops. How do you find the regression?**

Pin the hub revision and pooling contract. Compare tokenizer outputs and masks, then numerical outputs of a reference JAX or PyTorch path and the exported runtime. Inspect precision and operator placement. Re-run judged retrieval including multilingual inputs. Faster kernels cannot repair incorrect pooling.

## 12.2 · Application composition

**Original lesson references** K1.3 K3.3 K4.3

**How would you implement the same extraction twice?**

Freeze loader output, retriever order, prompt and schema. Pass identical evidence through a direct SDK adapter and a chain with an explicit parser. Capture both payloads. Compare normalized values, refusal status, retries and total usage. If the chain adds history or duplicates a passage, fix that boundary before comparing model quality.

**Follow-up task** Demonstrate one intentional contract failure and its resolution.

## 12.3 · Agent runtimes

**Original lesson references** K2.3 K5.3 K7.3 K8.3 K9.3

**How do you compare agent runtimes for an approval workflow?**

Model the same task as a LangGraph state machine and a Microsoft Agent Framework workflow with saved checkpoints. An SDK handoff changes control, a CrewAI role describes responsibility, Pydantic AI dependencies provide scoped services and ADK agents coordinate tasks. Interrupt after a simulated write. Compare recovered state, child traces and receipt reconciliation.

**Follow-up task** Show which component persists checkpoints and why an external receipt remains necessary.

### T20 · Microsoft Agent Framework

**What persists when an enterprise approval workflow pauses?**

Persist workflow checkpoint state to a suitable durable backend and retain the run identity outside the process. Resume on compatible code with fresh authorization. Compare crash recovery with a LangGraph checkpointer using the same side-effect fixture. Validate business receipt reconciliation separately from graph recovery.

## 12.4 · Portability and maintenance

**Original lesson references** K11.3 B46 L22.2

**How do you preserve tool behavior across backends?**

Make model capability discovery explicit. Normalize provider events to typed start, delta, complete, refusal and error records. Distinguish increments from replacement snapshots. Assemble per-call JSON only on completion. Freeze fixtures before using DSPy to optimize prompts, or a protocol change can be mistaken for quality improvement.

**Follow-up task** Test two interleaved calls, a missing completion and a changed schema.

## 12.5 · Architecture and production scenario

**Original lesson references** B46 K6.4 K10.4

**What do you put in the framework migration matrix?**

Record package lock, license, maintenance status, model capability, test fixture and expected event sequence. Keep generation, retrieval, tools and telemetry behind owned interfaces. Replay legacy deltas and modern full-argument snapshots. Reject duplicate terminals and compare side-effect counts before migrating traffic.

**Follow-up task** Give one pass and one fail row and identify who can authorize promotion.

## 13.1 · Trust and harm

**Original lesson references** S26.2 S27.2 S28.1 S29.1

**How would you assess a benefits drafting assistant?**

Map applicant data, untrusted attachments, model boundary, reviewer and publication sink. Threats include disclosure and unsupported denial. Privacy owns minimization, service owners own isolation, domain reviewers own evidence and an independent channel handles appeals. Audit representation and subgroup omissions as well as aggregate accuracy.

**Follow-up task** Map a sensitive field and a harm to named decision owners and test evidence.

## 13.2 · Data protection

**Original lesson references** S17.4 S18.4 S19.2 S20.2

**How do you prove a withdrawn permission is effective?**

Intersect role, organization, purpose and current assignment. Apply filters before retrieval, encrypt stored material and resolve secrets outside model inputs. Revoke active grants, invalidate caches, expire derived memory and replay tombstones after restore. Test same-name resources under two tenants and verify backup retention exceptions.

**Follow-up task** Exercise a hot cache after revocation and show a denied trace.

### T21 · Presidio, OPA, Vault

**Can a team use a PII detector as a permission engine?**

No. Presidio can detect candidate identifiers and apply masking. OPA can evaluate an explicit access policy with trusted attributes. Vault can manage credential access. Redact before export, deny if the policy service is unavailable for high-risk actions and verify a synthetic marker never reaches traces. Detection misses remain possible.

## 13.3 · Application defenses

**Original lesson references** S1.5 S2.5 S8.5 S10.5

**How would you prevent a retrieved email from triggering a transfer?**

Treat every external passage as untrusted. Give the summarizer no payment capability. Validate proposed arguments in an isolated executor with destination controls and independent user approval. Encode output for its actual sink. Use synthetic markers and verify zero exposure in tool calls, logs and renderers.

**Follow-up task** Prove a denied operation by checking downstream receipts and egress records.

### T22 · NeMo Guardrails, Guardrails AI, Garak

**How do you evaluate a guardrail stack without confusing a filter with a security boundary?**

Use conversation policies for allowed flows and validation for output structure. Evaluate representative and adverse synthetic cases in an approved isolated fixture. Review authorized Garak assessment findings alongside false refusals. Enforce permissions at the resource service regardless of model or guardrail verdict. Record harmful effects and blocked proposals separately.

## 13.4 · Governance and assurance

**Original lesson references** S6.3 S25.2 S26.5 S12.5

**Which risks can block this model bundle?**

Require trusted artifact lineage and quarantine unreviewed feedback. Set attempt and resource ceilings. Maintain a register with a hazard, owner, affected cohort, evidence, residual risk, stop rule and escalation path. Example: a cross-tenant disclosure blocks the release and triggers containment and privacy review. Affected users need a correction or appeal channel.

**Follow-up task** Write a second row for biased outcomes with a slice threshold and a review date.

## 13.5 · Architecture and production scenario

**Original lesson references** S9.5 S30.5 J4.7

**A supplier email proposes a new bank account. What trace should exist?**

The model can propose a review but lacks transfer authority. Policy logs an opaque decision ID and denial reason. An authorized human verifies the change through a separate approved channel. Persist a bounded approval with actor and target. Revoke access mid-run and demonstrate no downstream change and a reconciled audit event.

**Follow-up task** Show an allowed and denied path without raw account details.

## 14.1 · Measurement design

**Original lesson references** E1.2 E27.1 B55

**Which metric would you use for a policy summary?**

Stratify by task and severity and include unanswerable examples. Exact match suits fixed labels. Token F1 balances precision and recall. ROUGE-1 measures unigram overlap and ROUGE-L uses a longest common subsequence. Semantic embeddings reward paraphrases. None guarantees polarity, so verify quantities and negation with separate checks.

**Follow-up task** Score a nearly identical but contradictory pair and state the stop rule.

## 14.2 · Component evaluation

**Original lesson references** E11.4 E7.1 E13.2 E5.3

**How do you locate a missing exception in a RAG answer?**

Check authorized recall and precision at k, first-hit rank, graded nDCG and ranked context precision. If the clause never appears, label retrieval. If reranking or packing removes it, label that stage. If it is present but ignored, inspect synthesis and citation entailment. Include correct abstention on insufficient evidence.

**Follow-up task** Give an oracle replay and report separate coverage and faithfulness.

## 14.3 · Agent and judge evaluation

**Original lesson references** E6.4 E4.3 E3.4

**How do you grade two correct but different tool sequences?**

Validate arguments, mandatory preconditions, receipt set and final state. Permit independent reads in either order. Penalize extra attempts and count all costs. For subjective quality blind reviewers, swap judge presentation order and calibrate against adjudicated disagreement cases. A valid end state cannot excuse a forbidden intermediate effect.

**Follow-up task** Show two allowed paths and one denied path ending with the same prose.

### T23 · Inspect AI, Fairlearn

**How do you evaluate a tool-using assistant across user groups?**

Define an Inspect AI task with isolated tools, test cases and a scorer tied to receipts. Export one scored outcome per independent unit. Use Fairlearn MetricFrame or matched grouping to compare rates and counts under approved attribute policies. Report missing labels, uncertainty and delayed outcomes before selecting a release.

## 14.4 · Online evidence

**Original lesson references** P19.5 O38.3 E26.2

**How would you decide whether a two-point gain warrants rollout?**

Average repeated trials within case, resample matched independent users with replacement and compute the mean difference on each sample. Size the experiment for a meaningful effect and observed variability. Randomize by account where needed. Wait for mature labels and require a favorable interval, no critical harms and acceptable cohort changes.

**Follow-up task** Calculate an interval and explain how selection bias survives more resampling.

## 14.5 · Architecture and production scenario

**Original lesson references** E20.3 E21.2 E15.3

**Offline quality rises while escalations increase in one language. What changes?**

Group traces by language, resolved prompt, corpus and model revision. Link retrieval and tool spans using opaque IDs. Compare escalation, time to first token, inter-token p95 and spend per verified success at fixed cohort weights. Review affected cases and add a release-blocking language slice with minimum sample size.

**Follow-up task** Produce a cohort comparison, a sanitized example and revised gate.

## 15.1 · Cloud building blocks

**Original lesson references** C11.2 C12.2 C13.2 C14.2

**How would you serve private RAG in one AWS account?**

Place the API in private subnets, use workload roles, a private database, S3 endpoint, SQS delivery and an approved Bedrock runtime interface endpoint with private DNS where supported. Constrain endpoint and identity policies. Compare SageMaker AI custom hosting, Microsoft Foundry and Google’s managed inference options on residency and operating control.

**Follow-up task** Validate permitted access and denied public egress from the workload network.

## 15.2 · Deployment patterns

**Original lesson references** C2.2 C12.1 C27.3

**How would you choose a managed endpoint, container, serverless job or edge runtime?**

For sustained interactive inference keep warm capacity. Use batch for large offline inputs, serverless for compatible bursts and edge execution for disconnected work. Pin image and weights. Inject credentials at runtime. Startup protects initialization, readiness follows model warm-up and liveness detects a restartable hang. Test traffic during cold starts.

**Follow-up task** Prove an unloaded instance cannot receive production work and a shared outage does not cause restart loops.

## 15.3 · GPU serving

**Original lesson references** C8.2 L17.3 D12.2

**What knobs would you test under a long-prompt burst?**

Paged KV allocation limits fragmentation. Continuous batching admits new sequences, prefix reuse avoids repeated prefill and chunked prefill limits long prompt interference. Speculative decoding costs draft work and depends on acceptance. Sweep input length and concurrency at fixed output length. Record time to first token, inter-token gaps, memory and goodput.

**Follow-up task** Provide cold and warm curves and reject settings exceeding the tail objective.

### T24 · TensorRT-LLM, NVIDIA DCGM, KServe, Ray Serve

**When should you optimize GPU kernels rather than add replicas?**

Compare serving-engine throughput with the same precision and quality floor. Correlate DCGM device utilization and memory signals with queue age and prefill time. A TensorRT-LLM runtime affects model execution. KServe or Ray Serve can manage routing and deployment. Fix CPU starvation before buying accelerators.

## 15.4 · Capacity and recovery

**Original lesson references** F26.1 L9.3 D12.3

**How do tensor, pipeline, data and expert parallelism constrain placement?**

Tensor ranks split layer operations and communicate frequently. Pipeline stages exchange activations and incur bubbles. Data replicas serve independent batches. Expert ranks exchange routed tokens and can skew. Separate prefill and decode pools must move KV data. A 512 MiB transfer at 16 GiB/s takes at least 31.25 ms before coordination. Compare that with avoided queue time.

**Follow-up task** Calculate a zone-loss reserve, check regional quota and justify reserved versus burst capacity.

## 15.5 · Architecture and production scenario

**Original lesson references** D12.1 C27.4 C26.1

**The average active sequence doubles in length. What do you do?**

Separate ingress, scheduler, inference and storage. Budget cached and future tokens before admitting work. Observe queue age, prefix hits, peak memory and preemptions. Bound output, reduce batch concurrency or use an approved fallback while scaling. Rehearse failover with a mixed prompt trace and verify recovery targets.

**Follow-up task** Show current capacity, overload test, rollback and a repeatable load curve.

## 16.1 · Requirements

**Original lesson references** D1.1 D8.2 C23.4

**How do you turn a voice support journey into measurable constraints?**

Define who may call and which actions require confirmation. Measure completed calls, interruption lag, verified receipts, freshness and cost by region. At eight starts per second and 240 seconds mean call duration, expect 1,920 active calls. Separate successful transport from resolution and set a hard gate for unauthorized writes.

**Follow-up task** Specify eligible denominator, objective window and acceptable degradation.

## 16.2 · Reference architectures

**Original lesson references** D3.2 S18.5 O23.1

**Which parts of an agent request should be synchronous?**

Check identity, current permission and immediate read eligibility synchronously. Dispatch scans and tools through durable jobs and usage events in batches. Gateways select approved models and bounded fallbacks. Exact keys include tenant, intent and version. Semantic reuse also requires equivalent conditions and source authorization. Recheck before delivery.

**Follow-up task** Draw a stale-hit denial and a safe fallback path.

### T25 · OpenAPI, gRPC, Kafka clients

**How do you migrate a synchronous endpoint to queued execution?**

Version the OpenAPI acceptance response and expose a status resource. Use gRPC for internal bounded calls with deadlines where appropriate. A Kafka event carries a stable operation key, schema revision and permitted identity reference. Enforce idempotency beyond broker delivery. Test a timeout followed by a successful late receipt.

## 16.3 · Enterprise integration

**Original lesson references** D3.1 J11.5 J12.5

**How would you delete a tenant’s document across regional cells?**

Verify the tenant and residency mapping. Fence reads, persist a versioned tombstone and publish via outbox. Remove primary objects, vectors, summaries, caches, memory and subscriptions. Track acknowledgments as a saga. Reject stale schema events and route retention exceptions to accountable review. Apply tombstones before restored stores serve traffic.

**Follow-up task** List evidence of deletion, failed-step recovery and legal-hold ownership.

## 16.4 · Trade-off analysis

**Original lesson references** D5.3 C28.4 P28.3

**When would you buy a long-context API instead of building agentic RAG?**

For a small authorized packet, compare direct context with retrieval using identical questions, output caps and safety targets. Add an agent only if adaptive steps improve verified outcomes. Compare peak in-flight demand, monthly input and output costs, transfer charges and staff. Test provider loss and a bounded extractive fallback before committing.

**Follow-up task** Show a crossover volume and a second design that meets identical objectives.

## 16.5 · Architecture and production scenario

**Original lesson references** O1.3 C25.2 C26.4

**What happens if a provider fails as 20 requests/s become 200?**

The control plane distributes signed routes, quotas and policy. The data plane uses last verified rules. With only 60 approved fallback requests/s, shed or defer 140/s. Reserve critical reads, block unsafe writes and expire stale work. Five minutes of full buffering would add 42,000 items. Define restore time, tolerable loss and decision owner before testing.

**Follow-up task** Document alternatives, cost boundary, failure matrix and measured recovery exercise.

## 17.1 · Document extraction

**Original lesson references** J2.2 J2.5 D7.1

**How do you ship an auditable first extractor?**

Tie each field to document revision, page and coordinates. Validate typed amounts and vendor identity. Detect duplicate business keys even across rescans. Route missing or uncertain fields to review. Measure exact cents and abstentions by layout, including unreadable examples. Approval requires evidence separate from confidence.

**Follow-up task** Run a layout-specific extraction test and preserve the original page evidence.

## 17.2 · Enterprise knowledge assistant

**Original lesson references** J1.1 J1.6 J1.10

**How would you replay an unsupported multilingual answer?**

Save an authorized redacted fixture containing query language, encoder, index version, ordered hits, packed spans and output. Compare the frozen run with a corrected packing pass and a gold-context run. Record empty retrieval and outdated evidence separately. Restrict feedback to reviewed cases.

**Follow-up task** Prove the corrected source was authorized at the relevant time and survives packing.

## 17.3 · Transactional support agent

**Original lesson references** J6.3 J11.2 B44

**How would you test a CRM ticket escalation after worker failure?**

Use a sandbox CRM with a receipt lookup. Kill the worker after commit and before checkpoint. Restart from a durable operation key, reconcile the receipt, preserve staff overrides and cap retries. If the wrong change was committed, issue a separate authorized compensation. Stop loops on repeated state.

**Follow-up task** Show one ledger effect, recovered task state and an incident trace.

## 17.4 · Analytics and voice systems

**Original lesson references** B59 J9.3

**A dashboard doubles revenue while voice responses slow down. How do you diagnose both?**

For analytics inspect join grain, preaggregate child rows and compare to an independent ledger total. Compile a typed semantic request into allowlisted parameterized SQL with tenant constraints, read-only access, row limits and timeouts. For voice trace speech end, ASR finalization, generation, playback and handoff. Check that interruption drops old audio.

**Follow-up task** Provide a wrong and corrected total plus a stage-by-stage latency comparison.

## 17.5 · Architecture and production scenario

**Original lesson references** J3.4 E20.3 C28.3

**Cost per success doubles with identical average latency. What would you present?**

At 10:00 UTC success drops from 90 to 45 per 100 requests at $9 spend. Cost rises from $0.10 to $0.20. Freeze rollout, preserve sanitized routing evidence and switch to the last good route. Compare p50 and p95 by cohort, replay failed cases and verify recovery before reopening. Assign a service owner to the new gate.

**Follow-up task** Produce a measured before-and-after table, timeline, customer mitigation and prevention test.

### T26 · Locust, OpenTelemetry

**Why might a load test understate a production regression?**

A closed-loop user test can issue fewer requests as responses slow. Compare intended and achieved arrivals while controlling concurrency, prompt lengths, warm cache and provider quotas. Use correlated spans to isolate queue delay. Report rejection rate, task goodput and recovery time after the load stops.
