# LLM fine-tuning and open-source model engineering

27 topics • 135 core questions • 9 framework interviews • 6 Python exercises. The 27 advanced follow-ups are included in the 150 entries. Topic numbering follows the requested sequence. The syllabus links point to domain 9 of the approved master index.

Use Critical for independent engineering practice, High for design depth and Medium for specialist follow-ups. Answer aloud with an example, a failure mode and the metric you would use to decide. All operational numbers below are illustrative except for the labeled CPU lab results.

## Training decisions and release workflows

### RAG or fine-tuning • run a controlled comparison

Start with a pinned base model and a representative held-out set. Compare a strong prompt, production retrieval and hand-verified evidence. If verified evidence fixes the answer, improve ingestion, filtering, retrieval or packing. If correct evidence is present and a repeated behavior error remains, test SFT or preference optimization. Add a tuned-plus-retrieval arm and compare accepted-task cost, groundedness, retention and latency. Keep evaluation cases separate from training and optimizer selection.

### Choose the right source of truth

Use RAG for changing policy wording, document evidence and access-controlled knowledge. Use an authorized API or SQL service for live balances, availability and calculations. Use deterministic validation for exact schemas and business rules. Consider tuning for consistent tone, intent classification, extraction behavior or tool selection. A support system can retrieve return terms, check a live order, use a tuned classifier and keep refund authority in application code.

### When tuning becomes a requirement

Suppose an on-device classifier cannot call external services, large prompts violate its latency budget and a frozen model fails the minimum recall for urgent tickets. If a tuned checkpoint passes recall, precision, latency and prior-task gates where other eligible approaches fail, the deployment has a measured need for adaptation. This is a conditional conclusion. Do not use training as the mechanism for removing access to a document.

### Open-weight model intake

Record the exact checkpoint, base dependencies, tokenizer, remote code requirements, architecture and revision. Review the actual license, acceptable-use terms, attribution, redistribution, derivatives and synthetic data rights with the owner. Downloadable weights alone do not establish an open-source license. Prefer reviewed code and safe tensor formats. Verify the target runtime supports the architecture, context settings and adapter layout before paying for training.

### Workflow 1 • supervised adaptation

Source approval → deduplicate and group splits → render chat template → audit labels → overfit one tiny batch → run baseline and rank sweep → select checkpoint → test retention → reload in serving engine. Save processed-data version, base revision, trainable keys, effective token batch, optimizer and scheduler settings, seed, metrics and package lock. For training recovery also retain optimizer, RNG and data position. For serving, export only the required inference bundle.

### Workflow 2 • preference optimization

Start from a supervised checkpoint. Collect blinded comparisons with consistent prompt context, review ties and filter contradictions. For DPO, verify response-only sequence scores and freeze the reference. For PPO, version rollout policy, reward model and value estimates and bound policy lag. Compare both with the SFT baseline on human-reviewed cases and independent checks. Monitor reward hacking, response length and unsafe changes.

### Workflow 3 • compression and deployment

Compare the base, unmerged adapter, merged floating-point model, converted format and low-bit artifact using identical prompts and tokenization. Build calibration data separately from final evaluation. Run a cold start and warm load test, then shadow read-only traffic and canary by stable cohort. Roll back the full model, tokenizer, adapter and decoding bundle if a critical slice fails. Keep the earlier serving image available until recovery is tested.

### Hardware worksheet • model weights

For seven billion parameters, ideal payloads are 14 GB at BF16, 7 GB at eight bits and 3.5 GB at four bits. The 16-byte AdamW illustration is 112 GB before activations, workspaces and communication. Four identical shards would average 28 GB of those states only under ideal full partitioning. This is a lower-bound planning exercise, not a guarantee that a specific GPU fits.

### Hardware worksheet • context and serving

For a conventional 32-layer decoder with eight KV heads, head dimension 128 and two-byte cache elements, one 8,192-token sequence needs 2 × 32 × 8 × 128 × 8,192 × 2 bytes, or 1 GiB for KV. Sixteen full sequences need 16 GiB before cache sharing or block overhead. During ordinary teacher-forced training disable inference caching where appropriate and measure saved activations instead.

### Hardware selection and failure triage

For 16–24 GiB cards, start with a measured small model or low-bit adapter trial at microbatch one. For 48–80 GiB cards, compare higher-precision adapters and longer contexts against throughput. For multi-GPU training, profile collective time, memory peaks at gathers and checkpoint saving, topology, CPU RAM and disk. Verify precision and kernel support on the specific device. Test the longest real batch and first optimizer step before reserving a fleet.

### Benchmark and release checklist

Track masked validation loss, exact or executable task success, held-out retention, safety, useful abstention, time to first token, inter-token latency, tail latency and cost per accepted result. Pin model revision, prompt, chat template, decoding settings, batch size, concurrency and hardware. Keep test labels independent of synthetic generation and quantizer calibration. A release requires success on critical cohorts even when the aggregate improves.

## Topic index

1. Pretraining · Syllabus 9.1
2. Fine-tuning decisions · Syllabus 9.1
3. Supervised fine-tuning · Syllabus 9.2
4. Instruction tuning · Syllabus 9.2
5. RLHF · Syllabus 9.4
6. Direct Preference Optimization • DPO · Syllabus 9.4
7. Proximal Policy Optimization • PPO · Syllabus 9.4
8. LoRA · Syllabus 9.3
9. QLoRA · Syllabus 9.3
10. Parameter-efficient fine-tuning • PEFT · Syllabus 9.3
11. Full fine-tuning · Syllabus 9.3
12. Quantization fundamentals · Syllabus 9.4
13. Four-bit and eight-bit inference · Syllabus 9.4
14. GPTQ · Syllabus 9.4
15. AWQ · Syllabus 9.4
16. GGUF and local inference · Syllabus 9.4
17. Model pruning · Syllabus 9.4
18. Knowledge distillation · Syllabus 9.4
19. Model compression strategy · Syllabus 9.4
20. Dataset preparation · Syllabus 9.2
21. Synthetic data generation · Syllabus 9.2
22. Training and validation · Syllabus 9.2
23. Overfitting · Syllabus 9.2
24. Catastrophic forgetting · Syllabus 9.4
25. GPU memory management · Syllabus 9.3
26. Distributed training · Syllabus 9.3
27. Model benchmarking and release · Syllabus 9.4

## 1. Pretraining

### 1.1 What does causal language-model pretraining optimize?

*Concept · Beginner · High*

It minimizes average negative log probability of the next token given earlier tokens. One forward pass scores many positions using a causal mask. At generation time future tokens are unavailable, so the model extends its own prefix one step at a time.

### 1.2 How would you design a pretraining corpus?

*Technical · Intermediate · High*

I track provenance and permitted uses, filter sensitive or poor-quality records, deduplicate near copies and isolate evaluation sources. I sample languages and domains deliberately. I version the mixture and tokenizer so a loss change can be traced to the data actually seen.

### 1.3 When is continued pretraining a better choice than SFT?

*Comparison & design · Advanced · High*

I consider it when the model struggles with domain language and I have a large clean corpus but few demonstrations. For example, technical maintenance manuals could teach terminology. I still use labeled examples to teach the response contract and retrieval for current service bulletins.

### 1.4 Loss spikes after resuming a long training job. Where do you look?

*Troubleshooting · Advanced · High*

I compare the restored optimizer moments, scheduler step, precision state, random generators, data cursor and effective batch size. I replay the next batch on a known checkpoint. Reloading weights alone can silently change the optimization path.

### 1.5 How would you allocate compute between more parameters and more tokens?

*Advanced follow-up · Expert · High*

I run small matched experiments over model size and data volume, then compare held-out loss and target-task quality. I include serving cost because a larger model costs more on every request. I check data quality and repeat exposure before extrapolating a scaling trend.

### 1.6 How do you turn a Hugging Face Transformers checkpoint into a reproducible training run?

*Framework · Advanced · High*

I load AutoTokenizer and AutoModelForCausalLM from the same pinned revision. I inspect the chat template and validate one batch before handing model, datasets, collator and TrainingArguments to Trainer. I reload the exported result and compare generation on fixed inputs. Trainer simplifies orchestration, but a custom loop helps when loss normalization or scheduling needs finer control.

**Verification** — Record tokenizer files, template, special IDs, model config, generation config and package lock. [Transformers reference](https://huggingface.co/docs/transformers/en/training)

## 2. Fine-tuning decisions

### 2.1 What does fine-tuning change?

*Concept · Beginner · Critical*

It updates pretrained weights or a smaller set of additional parameters using a chosen training objective. The learned behavior persists across requests when that checkpoint or adapter is loaded. A prompt or retrieved passage affects a request without performing an optimizer update.

### 2.2 How do you diagnose whether a task needs tuning?

*Technical · Intermediate · Critical*

I replay failures with correct evidence, a clear prompt, valid examples and deterministic output checks. If errors disappear when evidence is fixed, I repair retrieval. If a repeated behavior gap survives those controls, I benchmark a small tuning experiment on held-out cases.

### 2.3 When is RAG preferable to fine-tuning?

*Comparison & design · Advanced · Critical*

I favor retrieval for changing, private or source-specific knowledge. A benefits assistant must use the policy valid on the employee’s date and region. Retrieval supports updates, citations and access revocation. Encoding facts in weights makes those controls difficult.

### 2.4 A manager wants to tune weekly price changes into a model. What do you propose?

*Troubleshooting · Advanced · Critical*

I fetch the current price from an authorized pricing service and give the model the verified amount and currency. I test stale-cache behavior and point-in-time queries. If it repeatedly explains discounts incorrectly, I might tune the explanation behavior separately.

### 2.5 When is fine-tuning genuinely necessary?

*Advanced follow-up · Expert · High*

I would require evidence that a fixed base model cannot meet a stable behavior target with permitted prompting, tools or retrieval under the service constraints. If a small local model must classify confidential tickets within a strict latency budget and an adapter alone passes the held-out gates, tuning is justified for that deployment.

## 3. Supervised fine-tuning

### 3.1 How is SFT different from pretraining?

*Concept · Beginner · Critical*

Both can use token cross-entropy. SFT uses selected demonstrations of desired behavior, often conditioning on a prompt and scoring the target reply. The data distribution and loss mask define what the model is rewarded for producing.

### 3.2 How do you align labels in a causal model?

*Technical · Intermediate · Critical*

Position t predicts token t plus one. I check whether the model shifts labels internally. With manual shifting I align logits excluding the last position to labels excluding the first. I mask non-target labels and verify the first supervised token by decoding it.

### 3.3 How would you handle multiple assistant turns?

*Comparison & design · Advanced · Critical*

I render the complete conversation with the checkpoint’s chat template. I supervise the intended assistant spans and end markers, preserving user and tool messages as input. I decide whether to score every assistant response or only the final one based on the quality of earlier turns.

### 3.4 Training returns a zero or invalid loss on some batches. Why?

*Troubleshooting · Advanced · Critical*

I count nonignored target tokens by row and batch. Truncation may remove the response or a template mismatch may mask every label. I reject empty targets before training and verify padding, label shifting and the denominator used for the mean.

### 3.5 Why can gradient accumulation disagree with a large batch?

*Advanced follow-up · Expert · High*

If each microbatch loss is averaged independently, short replies may get too much weight. For a token-weighted objective I normalize summed loss over all valid targets in the effective batch. I compare gradients with dropout disabled and account for distributed gradient averaging.

### 3.6 How do TRL SFTTrainer and DPOTrainer differ in data and objective?

*Framework · Advanced · High*

SFTTrainer learns from target token labels. DPOTrainer consumes preference pairs and compares conditional policy and reference scores. I verify prompt boundaries and shared chat formatting. For assistant_only_loss I confirm the template supplies assistant masks. A trainer can accept well-formed data whose labels are still wrong.

**Verification** — Print supervised token spans and chosen versus rejected endings for a small audited batch. [TRL reference](https://huggingface.co/docs/trl/en/sft_trainer)

## 4. Instruction tuning

### 4.1 How does instruction tuning relate to SFT?

*Concept · Beginner · Critical*

Instruction tuning describes teaching a model to follow requests. SFT is a common training method for doing that. A model trained to correct spelling from paired strings is also supervised, even if its dataset contains no natural-language instructions.

### 4.2 What makes a strong instruction example?

*Technical · Intermediate · Critical*

The request has a clear goal, the context is sufficient or deliberately incomplete, and the response demonstrates the desired behavior. I include counterexamples, clarification requests and missing-data cases. The target must be correct even when the input contains a misleading assumption.

### 4.3 How would you teach a model to distinguish summarization from extraction?

*Comparison & design · Advanced · Critical*

I pair the same source with different requests. One target paraphrases the key points while another copies specific fields exactly. I reserve new documents and instruction phrasings for evaluation and measure both task selection and fidelity.

### 4.4 A tuned model follows the template but ignores new constraints. What happened?

*Troubleshooting · Advanced · Critical*

It may have learned repeated wording or field order. I construct contrast pairs that change just one instruction and inspect whether the answer changes appropriately. I rebalance templates and include varied combinations of constraints before adding training steps.

### 4.5 How would you evaluate instruction following independently from knowledge?

*Advanced follow-up · Expert · High*

I provide all required facts in the input, vary only the requested transformation and use deterministic checks for required fields, ordering and length. I separately score factual preservation. This reveals whether failures come from following the request or understanding the evidence.

## 5. RLHF

### 5.1 How can a pairwise reward model reward verbosity rather than helpfulness?

*Concept · Beginner · High*

A training set can systematically prefer longer completions. Hold meaning fixed, vary length and swap presentation order. Measure preference flips by annotator and audit high-reward failures. Balance comparisons, re-evaluate against independent humans and monitor divergence from the reference policy during optimization.

### 5.2 How is a pairwise reward model trained?

*Technical · Intermediate · High*

For each prompt I score the preferred and rejected replies. A common loss is negative log sigmoid of the preferred score minus the rejected score. It rewards ordering. The absolute score is not automatically a calibrated measure of answer quality.

### 5.3 How would you collect preferences for enterprise support?

*Comparison & design · Advanced · High*

I sample permitted requests, hide model identities, randomize order and use a rubric covering correctness, tone, evidence and unsafe commitments. I permit ties or insufficient evidence. I double-label a subset and adjudicate disagreements before training.

### 5.4 Reward increases but users find the replies worse. What would you investigate?

*Troubleshooting · Advanced · High*

I compare independent human judgments with reward by length, confidence, topic and style. The scorer may reward verbosity or superficial politeness. I add examples where concise accurate replies win and test the revised reward model before further policy optimization.

### 5.5 Why retain a reference policy during alignment?

*Advanced follow-up · Expert · High*

A divergence penalty can discourage the model from moving too far from a useful starting distribution while optimizing an imperfect reward. Excessive regularization can suppress improvements. I monitor both divergence and independent behavior scores because proximity does not guarantee safety.

## 6. Direct Preference Optimization • DPO

### 6.1 What problem does DPO simplify?

*Concept · Beginner · High*

Standard offline DPO trains on preferred and rejected responses without a separately deployed reward model or online reinforcement-learning rollout loop. It compares how the policy scores both replies relative to a reference. It still requires high-quality preference pairs and training compute.

### 6.2 Explain the DPO loss in words.

*Technical · Intermediate · High*

I subtract the rejected response log probability from the chosen response log probability for both policy and reference. I take the difference between those two margins, multiply by beta and apply negative log sigmoid. Only response tokens contribute to conditional sequence scores.

### 6.3 When would you choose DPO over PPO?

*Comparison & design · Advanced · High*

I favor DPO for reliable offline comparisons and limited rollout infrastructure. I consider PPO when outcomes depend on interacting with an environment or a reward calculated on new samples. I compare independent success and operational cost rather than choosing by algorithm popularity.

### 6.4 Preference accuracy rises but chosen response likelihood falls. Is that possible?

*Troubleshooting · Advanced · High*

Yes. The rejected reply may be losing likelihood faster than the preferred one. I track each term separately, inspect generated samples and compare behavior against the supervised checkpoint. I check response lengths and pair construction before changing the objective.

### 6.5 How does beta affect DPO?

*Advanced follow-up · Expert · High*

Beta scales the relative margin inside the sigmoid and relates to the reference regularization in the derivation. It changes gradient scale and saturation. I tune it together with learning rate and evaluate achieved divergence. A larger value does not guarantee a particular measured drift in a finite run.

### 6.6 Implement the pairwise DPO objective.

*Python · Advanced · High*

I pass two response-level log scores per example, detach the reference and use log-sigmoid for numerical stability. Equal policy and reference margins produce log two. In real training I gather response token probabilities and mask padding before summing.

```python
def dpo(policy, reference, beta=.1):
    # Last axis is [chosen, rejected], each a sum of response log probabilities.
    margin = policy - reference.detach()
    return -F.logsigmoid(beta * (margin[...,0]-margin[...,1])).mean()
```

## 7. Proximal Policy Optimization • PPO

### 7.1 How does PPO train a language model?

*Concept · Beginner · High*

The policy samples responses, a scorer supplies rewards and a value estimate helps compute advantages. The optimizer makes bounded-incentive updates using the probability ratio between the current and rollout policies. I reevaluate fresh samples because the policy changes during training.

### 7.2 How does the clipped objective behave numerically?

*Technical · Intermediate · High*

With clip range 0.8 to 1.2, a ratio of 1.5 and positive advantage two, the smaller surrogate is 2.4 instead of three. For negative advantage minus two and ratio 0.5, the minimum is minus 1.6. Clipping limits incentives in the favorable direction.

### 7.3 How do rollout policy and reference policy differ?

*Comparison & design · Advanced · High*

The rollout policy generated the samples and supplies the old log probabilities for the update ratio. A reference policy usually remains fixed to anchor behavior through a divergence term. I version both because using the wrong log probabilities corrupts the update.

### 7.4 PPO diverges after increasing rollout throughput. What do you inspect?

*Troubleshooting · Advanced · High*

I compare rollout age, policy versions, reward scale, advantage normalization, clipping fraction and KL divergence. Faster collection may produce stale batches if updates outpace synchronization. I cap lag, synchronize workers and rerun with a smaller update schedule.

### 7.5 Why can PPO require substantially more memory than SFT?

*Advanced follow-up · Expert · High*

The system may hold policy, reference, reward and value components plus rollout tokens, old log probabilities, optimizer state and caches. Some components can share storage or run on separate devices. I budget generation and optimization phases separately and measure their peaks.

### 7.6 Implement the clipped PPO policy loss.

*Python · Advanced · High*

I exponentiate the difference between current and saved log probabilities. I compare the original and clipped surrogate with the sign of each advantage intact. This function covers only the policy term. Rollout collection, value loss and reference regularization belong elsewhere.

```python
def ppo_loss(new_logp, old_logp, advantages, eps=.2):
    ratio = (new_logp - old_logp.detach()).exp()
    a = advantages.detach()
    return -torch.minimum(ratio*a, ratio.clamp(1-eps,1+eps)*a).mean()
```

## 8. LoRA

### 8.1 What is the idea behind LoRA?

*Concept · Beginner · Critical*

I freeze a pretrained matrix and learn a low-rank update through two smaller matrices. For ordinary LoRA the effective weight is W plus alpha divided by rank times B times A. The adapter can be distributed separately or merged into compatible floating-point weights.

### 8.2 How many parameters does rank-eight LoRA add to a 4,096-square projection?

*Technical · Intermediate · Critical*

The two factors contain eight times 4,096 plus 4,096 times eight, which is 65,536 parameters. The full matrix has 16,777,216. The adapter is about 0.39% of that projection, excluding biases and other trainable modules.

### 8.3 Which layers would you target first?

*Comparison & design · Advanced · Critical*

I inspect actual module names and whether projections are fused. I compare attention-only targets with a broader set including MLP projections. I hold trainable parameter count or training cost approximately constant and measure task improvement, retention and serving overhead.

### 8.4 The adapter is loaded but outputs barely change. How do you debug it?

*Troubleshooting · Advanced · Critical*

I check target-module matches, active adapter name, learning rate, optimizer membership and factor norms. I compare logits with the adapter enabled and disabled on the same tokens. I also verify the exact base revision and that a merge was not applied twice.

### 8.5 Why can one LoRA factor have zero gradient initially?

*Advanced follow-up · Expert · High*

With B initialized to zero and A random, the initial product is zero and preserves the base output. The gradient into A includes B, so it can be zero on the first backward pass. B can still receive a gradient. I inspect both after several updates.

### 8.6 Count trainable low-rank factors for mixed projection shapes.

*Python · Advanced · High*

I sum rank times the input-plus-output width of each target. In grouped-query attention the key and value outputs may be narrower than the query projection. I derive dimensions from the loaded model and include separate trainable biases or heads in the final audit.

```python
def allocation(rank, dims):
    return sum(rank*(din+dout) for din,dout in dims)
```

## 9. QLoRA

### 9.1 How does QLoRA reduce training memory?

*Concept · Beginner · Critical*

It keeps the pretrained weights frozen in a low-bit representation and updates higher-precision low-rank factors. During computation the base weights are dequantized as needed. Gradients flow through the operation to trainable parameters without keeping optimizer states for the frozen base.

### 9.2 What are NF4, double quantization and paged optimizers?

*Technical · Intermediate · Critical*

NF4 uses a codebook designed for approximately normally distributed weights. Double quantization compresses quantization constants. Paged optimizers can manage memory pressure through paging. These address different memory costs and do not eliminate activation storage.

### 9.3 How do you choose between LoRA and QLoRA?

*Comparison & design · Advanced · Critical*

If the base fits comfortably at higher precision, ordinary LoRA may simplify kernels and deployment. I consider QLoRA when the frozen base dominates memory. I compare throughput and final deployed quality because a smaller storage footprint can add conversion overhead.

### 9.4 A four-bit model loads but training fails during backward. Why?

*Troubleshooting · Advanced · Critical*

Loading tests persistent weight memory. Backward also needs saved activations, gradients, workspaces and sometimes large logits. I measure memory around forward, backward and the first optimizer step, then reduce sequence length or microbatch size and test checkpointing.

### 9.5 How would you export a QLoRA adapter safely?

*Advanced follow-up · Expert · High*

I keep the original adapter and its base contract. For a merged deployment I load a compatible higher-precision base, merge once and quantize for the target runtime if needed. I compare the original training representation, merged model and final artifact because their outputs can differ.

### 9.6 What does bitsandbytes contribute to a QLoRA workflow?

*Framework · Advanced · High*

I load compatible linear modules using a BitsAndBytesConfig with four-bit weights, NF4, optional double quantization and supported compute precision. I prepare the model for low-bit training and attach trainable adapters. Eight-bit optimizers are a separate choice. I verify hardware and package support before forecasting savings.

**Verification** — Inspect module classes, actual compute dtypes, peak allocated memory and first-step state. [bitsandbytes reference](https://huggingface.co/docs/transformers/en/quantization/bitsandbytes)

## 10. Parameter-efficient fine-tuning • PEFT

### 10.1 What does PEFT include beyond LoRA?

*Concept · Beginner · Critical*

Parameter-efficient fine-tuning covers several ways to adapt a model with fewer trainable parameters. Examples include low-rank updates, bottleneck adapters, learned prompt embeddings and prefix tuning. The Hugging Face PEFT library implements methods in this family.

### 10.2 How does prompt tuning differ from prefix tuning?

*Technical · Intermediate · Critical*

Prompt tuning typically optimizes virtual input embeddings. Prefix tuning supplies learned representations to attention layers, often as extra keys and values. Both can leave base weights frozen. Virtual positions can still consume runtime memory and affect sequence budgets.

### 10.3 How would you serve adapters for multiple tenants?

*Comparison & design · Advanced · Critical*

I authenticate the tenant, resolve a permitted adapter revision and check compatibility with the immutable base. I cap the adapter cache and batch only compatible requests. I test simultaneous tenants and make sure one request cannot alter the active adapter for another.

### 10.4 Why did a saved adapter lose its classification accuracy after reload?

*Troubleshooting · Advanced · Critical*

A newly initialized classifier or changed embedding rows may have been trained but omitted from the artifact. I inspect trainable parameters against saved keys and configure required auxiliary modules for saving. I reload into a fresh process and compare logits before promotion.

### 10.5 Does training 1% of parameters reduce GPU memory by 99%?

*Advanced follow-up · Expert · High*

No. The base still occupies memory, and activations can be needed through much of the network. Savings mainly come from fewer gradients and optimizer states. I measure peak memory, training tokens per second and checkpoint size separately.

### 10.6 How would you implement LoRA with Hugging Face PEFT?

*Framework · Advanced · High*

I inspect model.named_modules(), build a LoraConfig with the intended task and targets, wrap the model with get_peft_model and inspect print_trainable_parameters(). I save the adapter and reload it with the identical base. Adapter sharing saves storage, while serving must enforce compatible versions and correct selection.

**Verification** — Compare adapter-on, adapter-off and merged logits in evaluation mode before quantization. [PEFT reference](https://huggingface.co/docs/peft/en/developer_guides/lora)

## 11. Full fine-tuning

### 11.1 What changes in full fine-tuning?

*Concept · Beginner · Critical*

All intended model parameters are trainable. This allows broad adaptation and requires storage for gradients and optimizer state across the network. I verify frozen flags and optimizer groups because accidental freezing or missing parameters can make a run misleading.

### 11.2 How do you estimate the memory of AdamW training?

*Technical · Intermediate · Critical*

One illustrative layout uses two-byte weights, two-byte gradients, four-byte master weights and two four-byte moments. That totals 16 bytes per parameter before activations. Some implementations use different gradient or master-weight layouts, so I check actual tensors.

### 11.3 When is full tuning worth testing?

*Comparison & design · Advanced · Critical*

I consider it when broad domain adaptation or a major tokenizer change remains weak after well-tuned adapters, and I have sufficient data and compute. I compare against higher-rank or broader adapters and include retention, deployment footprint and retraining frequency.

### 11.4 Full tuning damages general benchmarks within one epoch. What do you do?

*Troubleshooting · Advanced · Critical*

I return to an earlier checkpoint, verify label quality and inspect update magnitude. I test lower learning rates, shorter schedules and a permitted mixture of general examples. I require target improvements and retention thresholds to pass together.

### 11.5 How do you compare full tuning and LoRA fairly?

*Advanced follow-up · Expert · High*

I reuse the same base, evaluation splits, rendering and task metrics. I tune each approach within a declared budget and compare data exposure, GPU hours and inference cost. Equal learning rates alone can unfairly favor one method.

## 12. Quantization fundamentals

### 12.1 What is quantization?

*Concept · Beginner · Critical*

It represents values using fewer bits and a mapping back to approximate real numbers. This reduces storage and sometimes memory traffic. The trade-off depends on the errors introduced and whether the target runtime can use efficient low-precision kernels.

### 12.2 How does affine quantization work?

*Technical · Intermediate · Critical*

I divide a value by its scale, round it, add the zero point and clamp it to the integer range. To reconstruct it, I subtract the zero point and multiply by the scale. Clipping loses extreme values and rounding loses fine detail.

### 12.3 Compare post-training quantization and quantization-aware training.

*Comparison & design · Advanced · Critical*

Post-training methods convert an existing checkpoint, often with calibration data. Quantization-aware training simulates low-precision effects during optimization so the network can adapt. I start with post-training conversion and consider training when important regressions remain.

### 12.4 The quantized model is smaller but slower. Why?

*Troubleshooting · Advanced · Critical*

The runtime may unpack weights into a higher precision, fall back to unsupported kernels or spend more time on conversion than it saves in memory traffic. I profile prefill and decode separately at representative batch sizes on the deployment hardware.

### 12.5 How does group size affect quality and storage?

*Advanced follow-up · Expert · High*

Smaller groups get more local scales and can represent varying ranges better. They also store more metadata and may have less efficient kernels. I sweep supported group sizes and compare realized bytes per weight, task error and throughput.

## 13. Four-bit and eight-bit inference

### 13.1 How much raw weight memory does a seven-billion-parameter model need?

*Concept · Beginner · Critical*

At 16 bits it needs 14 decimal GB, at eight bits seven GB and at four bits 3.5 GB. These are ideal weight payloads. Group scales, unquantized layers, runtime buffers and KV cache increase the actual requirement.

### 13.2 What does W4A16 mean?

*Technical · Intermediate · Critical*

Weights are stored at four bits and activations use 16 bits under that scheme. It says little about accumulation, KV cache or optimizer precision. I inspect the actual runtime because a four-bit checkpoint does not imply four-bit arithmetic throughout.

### 13.3 When should you prefer eight bits?

*Comparison & design · Advanced · Critical*

I prefer it when it meets the memory target and preserves difficult tasks better, or when the backend has a faster eight-bit path. I choose four bits only after comparing real latency, concurrency and quality under identical decoding settings.

### 13.4 Low-bit conversion hurts rare product codes. How do you isolate the problem?

*Troubleshooting · Advanced · Critical*

I compare identical token IDs and inspect logit margins on affected spans before and after conversion. I evaluate exact identifiers separately from general language quality. I test higher precision for sensitive components and more representative calibration where applicable.

### 13.5 How do outlier-aware eight-bit methods work?

*Advanced follow-up · Expert · High*

Methods such as LLM.int8 separate unusually large activation features and process their contribution in higher precision while using lower precision for the rest. I measure how often that path runs because outlier distribution can affect both throughput and accuracy.

### 13.6 Simulate symmetric four-bit and eight-bit rounding.

*Python · Advanced · High*

I compute one scale per row and use a safe scale for an all-zero row. The exercise uses signed symmetric levels and stores codes in int8, so it measures approximation error without packing nibbles or benchmarking inference.

```python
def simulate(weights, bits):
    # Per-row symmetric fake quantization. Uses int8 containers even for four bits.
    if bits not in (4,8):
        raise ValueError("expected 4 or 8")
    limit = 2**(bits-1)-1
    peak = weights.abs().amax(dim=-1,keepdim=True)
    scale = torch.where(peak>0,peak/limit,torch.ones_like(peak))
    codes = (weights/scale).round().clamp(-limit,limit).to(torch.int8)
    return codes, scale, codes.float()*scale
```

## 14. GPTQ

### 14.1 What is GPTQ designed to do?

*Concept · Beginner · High*

GPTQ is a post-training weight quantization method. It uses approximate second-order information from calibration activations to reduce layer reconstruction error while converting weights. It can produce low-bit checkpoints without full retraining.

### 14.2 Why do calibration activations matter in GPTQ?

*Technical · Intermediate · High*

For a linear layer the output error depends on the difference between original and quantized weights acting on representative inputs. The activation Gram matrix approximates curvature for that reconstruction objective. Important directions can matter more than raw weight error suggests.

### 14.3 How is GPTQ different from simple rounding?

*Comparison & design · Advanced · High*

Simple rounding chooses nearby representable values independently. GPTQ can adjust remaining weights to compensate as groups of columns are quantized. I compare the improvement with extra conversion time and deployment kernel support.

### 14.4 GPTQ conversion becomes numerically unstable. What do you inspect?

*Troubleshooting · Advanced · High*

I check nonfinite activations, calibration diversity, poorly conditioned matrices and the implementation’s damping settings. I isolate the first failing layer and reproduce it on a small batch. I revalidate quality after changing stabilization settings.

### 14.5 Does a smaller reconstruction error guarantee better generation?

*Advanced follow-up · Expert · Medium*

No. Layer-local objectives can miss compounding errors and rare token decisions. I compare full-sequence behavior, structured validity and domain-specific outcomes on independent prompts. I keep the calibration set separate from the final quality benchmark.

## 15. AWQ

### 15.1 What does activation-aware weight quantization protect?

*Concept · Beginner · High*

AWQ uses activation statistics to identify salient channels and searches scaling choices that reduce the impact of weight quantization. It can protect important contributions while keeping a low-bit weight format. It does not require leaving every salient weight in floating point.

### 15.2 How can scaling preserve a full-precision layer while changing quantization error?

*Technical · Intermediate · High*

For a suitable diagonal scale S, the product of W times S and the inverse-scaled input equals the original output. Rounding the rescaled weights changes the error distribution. The runtime or surrounding layers must apply the compensating scaling correctly.

### 15.3 Compare AWQ with GPTQ.

*Comparison & design · Advanced · High*

AWQ emphasizes activation-informed scaling of salient channels. GPTQ uses approximate curvature to compensate weight quantization errors. I compare both on the same base, calibration domain, bit budget and supported backend before deciding.

### 15.4 An AWQ model performs well on chat but poorly on code. What would you test?

*Troubleshooting · Advanced · High*

I check whether calibration covered long identifiers, punctuation and indentation, then compare code execution tests with the original model. I verify the tokenizer and template first. I rerun calibration on a permitted mixed corpus and check general tasks for regressions.

### 15.5 How would you separate quantizer quality from backend performance?

*Advanced follow-up · Expert · Medium*

I compare reference outputs and dequantized behavior before timing optimized kernels. I measure native serving throughput on each supported format separately. If the same artifact behaves differently across engines, I investigate packing, scales and kernel implementations.

## 16. GGUF and local inference

### 16.1 What is GGUF?

*Concept · Beginner · High*

GGUF is a binary container for model tensors and metadata used by GGML-based tooling such as llama.cpp. It can hold different tensor types and quantization levels. A file extension alone does not specify the algorithm, precision or supported architecture.

### 16.2 What must survive conversion into GGUF?

*Technical · Intermediate · High*

I verify architecture metadata, tensor layout, vocabulary, special IDs, positional settings and chat formatting. I check several known prompts at higher precision before applying quantization. This separates conversion mistakes from low-bit quality loss.

### 16.3 How do you choose a GGUF variant for a laptop?

*Comparison & design · Advanced · High*

I estimate weight size, context cache, working memory and available RAM or VRAM. I compare supported variants under the intended CPU threading and GPU offload settings. I measure initial load, prompt processing and generation speed rather than choosing solely by file size.

### 16.4 A converted model emits repeated control tokens. Where do you look?

*Troubleshooting · Advanced · High*

I compare the rendered prompt, token IDs, end-of-turn handling and stop conditions with the original runtime. I inspect whether a chat template was applied twice. I reproduce the issue with an unquantized conversion before changing the quantizer.

### 16.5 Why can two files with similar four-bit labels have different sizes?

*Advanced follow-up · Expert · High*

Different tensor types can use different block layouts, scale metadata and mixed precision for important layers. I inspect the per-tensor inventory and realized file sizes. I avoid assuming a format label maps exactly to four bits for every parameter.

## 17. Model pruning

### 17.1 How do structured and unstructured pruning differ?

*Concept · Beginner · High*

Unstructured pruning sets individual weights to zero. Structured pruning removes groups such as channels, heads or layers and changes dense dimensions. Structured changes may be easier to accelerate on ordinary hardware, but can remove useful capacity in larger units.

### 17.2 How do you estimate which weights to remove?

*Technical · Intermediate · High*

Magnitude is a simple baseline. Activation-aware scores consider how much inputs use a weight, and reconstruction approaches estimate the effect on layer outputs. I compare saliency choices on held-out data and allocate lower sparsity to sensitive layers.

### 17.3 What does two-out-of-four sparsity mean?

*Comparison & design · Advanced · High*

In supported groups of four weights, two positions are retained under the specified layout. Speedup depends on compatible hardware, datatype, packing and kernels. I verify the actual exported structure and profile the operations that use it.

### 17.4 Half the weights are zero but the file size is unchanged. Why?

*Troubleshooting · Advanced · High*

A dense tensor still stores every zero. I need a suitable sparse representation or a physically smaller architecture. Sparse formats add index metadata and can hurt locality, so I measure both serialized size and real execution time.

### 17.5 How would you combine pruning with recovery training?

*Advanced follow-up · Expert · Medium*

I prune incrementally, check regressions after each stage and run a short recovery pass on representative data. I maintain the mask or enforce the target structure during updates. I recheck zero patterns after optimizer steps and export before claiming sparsity.

## 18. Knowledge distillation

### 18.1 What does a student learn from a teacher?

*Concept · Beginner · High*

The student can learn from teacher probabilities, intermediate features or generated responses. Soft targets reveal relationships among alternatives. Sequence-level distillation can use text outputs when logits are unavailable. I verify permission to use the teacher’s outputs for training.

### 18.2 Why multiply a soft-target loss by temperature squared?

*Technical · Intermediate · High*

In classic distillation, raising temperature softens the distributions and reduces logit-gradient magnitude. Multiplying the KL term by temperature squared approximately compensates at higher temperatures. I still tune its weight relative to hard-label cross-entropy.

### 18.3 How would you distill models with different tokenizers?

*Comparison & design · Advanced · High*

Direct token KL requires aligned distributions and positions. With different vocabularies I often generate verified teacher answers and tokenize them with the student tokenizer for SFT. I evaluate loss of rare symbols and alternative valid answers.

### 18.4 The student copies systematic teacher errors. What changes?

*Troubleshooting · Advanced · High*

I compare both models against independent labels, flag shared mistakes and replace unreliable targets with reviewed answers or executable checks. I mix human supervision into difficult slices. Agreement with the teacher is a diagnostic, not the deployment objective.

### 18.5 How do you decide whether distillation pays off?

*Advanced follow-up · Expert · High*

I add teacher generation, filtering, training and maintenance cost. I divide that fixed cost by savings per successful student request after escalation. If savings are nonpositive, there is no economic break-even. I also check whether the smaller model meets latency and privacy needs.

### 18.6 Combine a teacher distribution with hard labels.

*Python · Advanced · High*

I compute KL with student log probabilities and teacher probabilities in the same vocabulary, then mix the scaled KL with hard-label loss. I detach the teacher and verify that only the student receives gradients.

```python
def distill(student, teacher, labels, temperature=2., soft_weight=.6):
    # Inputs are valid token rows with a shared vocabulary, no padding.
    t = temperature
    kl = F.kl_div(F.log_softmax(student/t,dim=-1),
                  F.softmax(teacher.detach()/t,dim=-1),reduction="batchmean")
    return soft_weight*t*t*kl + (1-soft_weight)*F.cross_entropy(student,labels)
```

## 19. Model compression strategy

### 19.1 How do compression methods change the model?

*Concept · Beginner · High*

Quantization reduces representation precision, pruning removes connections or structures, and distillation transfers behavior to another model. LoRA primarily reduces adaptation cost and adapter size. It does not by itself shrink the required base checkpoint.

### 19.2 Which resource should you optimize first?

*Technical · Intermediate · High*

I profile memory, compute, bandwidth, queue time and cache growth for the target workload. A model dominated by long-context KV memory may benefit less from weight quantization than expected. I select the intervention against the actual bottleneck.

### 19.3 How would you order distillation, pruning and quantization?

*Comparison & design · Advanced · High*

A reasonable baseline is to train the student, apply any supported pruning and recovery, then quantize the final model. I retain intermediate artifacts and test each stage. Hardware-specific constraints can change that order, so I compare against a simple quantization-only baseline.

### 19.4 Individual compression stages pass, but the combined artifact fails. What now?

*Troubleshooting · Advanced · High*

I evaluate the original, each individual change, the combined model and an uncompressed export on the same cases. I inspect where error interactions appear. I may restore a sensitive layer or remove a stage that provides little extra benefit.

### 19.5 How do you choose among several acceptable compressed models?

*Advanced follow-up · Expert · High*

I eliminate candidates that fail mandatory safety, accuracy or capacity gates. Among the rest I compare cost per accepted request, tail latency and maintainability. I report the Pareto frontier so the team can see the quality cost of each additional saving.

## 20. Dataset preparation

### 20.1 What belongs in a training data manifest?

*Concept · Beginner · Critical*

I record source, permitted use, collection period, language, owner, transformation versions, split assignment and rejection counts. I retain stable lineage through deduplication and synthetic generation. This lets me reproduce a dataset and identify affected checkpoints after a deletion request.

### 20.2 How do you prepare conversational data for SFT?

*Technical · Intermediate · Critical*

I validate roles and ordering, apply the model’s template, inspect tokenized examples and build loss masks. I avoid adding special tokens twice. I record truncation and supervised token counts for every split and manually review representative decoded labels.

### 20.3 How do you prevent contamination across splits?

*Comparison & design · Advanced · Critical*

I group related conversations, customers, documents and synthetic descendants before splitting. I detect exact duplicates and near paraphrases and reserve later periods for time-sensitive tasks. I keep final test cases outside prompt optimization, calibration and data generation.

### 20.4 A training run learns to emit customer identifiers. What should happen?

*Troubleshooting · Advanced · Critical*

I pause release, restrict affected artifacts and investigate data provenance, duplication and leakage. I remove or transform disallowed records and evaluate an appropriate clean retraining path. I follow the organization’s incident process and verify future exports with approved privacy checks.

### 20.5 When does sequence packing change the training objective?

*Advanced follow-up · Expert · High*

If unrelated examples share attention, a later answer may depend on an earlier example. A separator token alone does not block attention. I inspect the trainer’s boundaries, position IDs and label masks and compare packed versus isolated examples under controlled conditions.

### 20.6 When would you choose Axolotl for a team training pipeline?

*Framework · Advanced · High*

I use a reviewed YAML recipe for the base model, dataset mapping, preprocessing, adapter settings and schedule. I run preprocessing first, inspect tokenized examples and train from a pinned configuration. Recipes are easy to compare, while hidden defaults can drift between releases. I archive the resolved configuration.

**Verification** — Rebuild one saved run from a clean environment and compare actual examples and counts before training. [Axolotl reference](https://docs.axolotl.ai/docs/getting-started.html)

## 21. Synthetic data generation

### 21.1 Why generate synthetic training data?

*Concept · Beginner · High*

It can increase coverage of rare workflows, multilingual requests and missing-information cases. I start from defined gaps, use permitted inputs and verify targets. Increasing record count alone can amplify repetitive patterns or incorrect assumptions.

### 21.2 How do you build a reliable generation pipeline?

*Technical · Intermediate · High*

I sample approved task specifications, generate varied inputs, compute or verify outputs, remove duplicates and record generator revision and settings. I sample the accepted and rejected pools for review. I keep derivative examples tied to their original source groups.

### 21.3 When should you generate inputs and compute labels in code?

*Comparison & design · Advanced · High*

For tasks such as invoice reconciliation, deterministic rules can supply reliable targets while a model varies the wording. I cover exceptions and boundary values explicitly. This makes it easier to separate language variation from arithmetic or policy errors.

### 21.4 A synthetic-heavy model speaks in one repetitive style. How would you fix it?

*Troubleshooting · Advanced · High*

I measure template overlap, lexical diversity and task outcomes on real requests. I rebalance toward reviewed real data and diversify instructions, scenarios and response lengths. I check for cases where filtering selected only one preferred style.

### 21.5 How do you establish the value of synthetic examples?

*Advanced follow-up · Expert · High*

I compare a real-only baseline with several mixture ratios at matched supervised-token budgets. I evaluate on untouched, naturally occurring cases and a separate targeted challenge set. I report accuracy, uncertainty and generation cost, including the cost of rejecting weak samples.

## 22. Training and validation

### 22.1 What are the main phases of a training run?

*Concept · Beginner · Critical*

I establish the baseline, audit the data, test a small batch, run the planned schedule and validate at fixed intervals. I select a checkpoint against a declared objective and reserve final testing for the frozen candidate. I repeat evaluation after conversion to the serving format.

### 22.2 How do you calculate effective batch size?

*Technical · Intermediate · Critical*

With two examples per device, eight accumulation steps and four data-parallel replicas, I process 64 examples per update. Tensor-parallel ranks processing the same examples do not multiply this count. With variable lengths I also track valid target tokens per update.

### 22.3 How do you choose a learning-rate schedule?

*Comparison & design · Advanced · Critical*

I start with a small sweep appropriate to the trainable parameter set. I use warmup when early gradients are unstable and compare decay schedules at equal optimizer steps. I track update norms, validation curves and task metrics rather than assuming a universal learning rate.

### 22.4 Validation loss improves while free generation deteriorates. Why?

*Troubleshooting · Advanced · Critical*

Teacher-forced loss measures predictions given correct prefixes. Generated replies depend on the model’s previous decisions and stop behavior. I inspect actual generations, response lengths, formatting and high-severity errors. I select checkpoints using the deployment task as well as loss.

### 22.5 How do you validate checkpoint resumption?

*Advanced follow-up · Expert · High*

I compare a continuous run with an interrupted one using the same data order and deterministic settings where possible. I restore optimizer, scheduler, random state, precision scaler and data position. I compare the next sample IDs, loss and parameter updates within numerical tolerance.

### 22.6 How would you evaluate Unsloth for faster adapter training?

*Framework · Advanced · High*

I use its supported model loader and adapter setup with an appropriate training loop. I match the baseline tokenizer, labels, attention boundaries, precision, sequence lengths and effective batch. I measure warm training tokens per second and peak memory. Optimized paths can be valuable, but kernel and checkpoint compatibility need validation.

**Verification** — Compare one-step gradients or losses within tolerance, then independently reload the adapter in the target engine. [Unsloth reference](https://unsloth.ai/docs/get-started/fine-tuning-llms-guide/lora-hyperparameters-guide)

## 23. Overfitting

### 23.1 How do you recognize overfitting?

*Concept · Beginner · Critical*

Training performance keeps improving while performance on genuinely unseen examples stalls or deteriorates. I look at task behavior and validation loss by cohort. A sudden gap can also indicate distribution shift or broken evaluation, so I inspect the data first.

### 23.2 How do you distinguish memorization from learning a useful transformation?

*Technical · Intermediate · Critical*

I create counterfactual examples with new identifiers, changed quantities and paraphrased instructions while keeping the rule constant. I check whether outputs adapt to those changes. Copying a familiar answer despite changed evidence indicates poor generalization.

### 23.3 Which interventions would you try first?

*Comparison & design · Advanced · Critical*

I remove duplicates, repair splits and increase coverage of difficult cases. I compare earlier checkpoints, shorter schedules, lower learning rates and appropriate regularization. For adapters I can reduce rank or target coverage, but that cannot repair a mislabeled dataset.

### 23.4 The lab reaches nearly zero training loss but zero correct held-out answers. How do you respond?

*Troubleshooting · Advanced · Critical*

I hold release and inspect the actual generated tokens and the four omitted combinations. The tiny dataset allows memorization. I compare earlier checkpoints, more diverse training combinations and multiple seeds. Four validation cases illustrate a problem but cannot estimate production accuracy.

### 23.5 Can repeated validation itself cause overfitting?

*Advanced follow-up · Expert · High*

Yes. Selecting many prompts, ranks and checkpoints against the same small validation set can adapt decisions to its noise. I maintain a separate final test set, group related cases and document how often I searched. A reused final set becomes development data.

## 24. Catastrophic forgetting

### 24.1 How does forgetting differ from overfitting?

*Concept · Beginner · Critical*

Forgetting is deterioration on previously learned capabilities after new training. Overfitting concerns poor generalization beyond training examples. A model can improve on unseen domain tasks while losing general instruction following, so I evaluate both directions independently.

### 24.2 How would you measure retention?

*Technical · Intermediate · Critical*

I save baseline scores on representative prior tasks and run identical prompts and decoding settings after adaptation. I report absolute changes and severe failures by cohort. I include old workflows, languages, refusals and structured output, not just a generic aggregate.

### 24.3 How can you reduce forgetting?

*Comparison & design · Advanced · Critical*

I test replay of permitted general examples, shorter schedules, smaller updates, reference-model regularization and separate adapters for conflicting tasks. I verify that replay does not dilute the new behavior. I choose from the measured target-versus-retention trade-off.

### 24.4 The base is frozen but the adapter damages earlier skills. How is that possible?

*Troubleshooting · Advanced · Critical*

The effective transformation includes the adapter during inference. Frozen base weights remain intact, but the active model can still produce different outputs. I compare base, adapter-on and adapter-off behavior and check routing before deciding whether to retrain.

### 24.5 How do you manage a sequence of domain updates over a year?

*Advanced follow-up · Expert · High*

I preserve anchor tasks and prior release fixtures, record adapter dependencies and compare every release with both the previous checkpoint and original base. Small repeated regressions can accumulate. I periodically compare sequential tuning with retraining from a stable base on a curated mixture.

## 25. GPU memory management

### 25.1 What consumes GPU memory during training?

*Concept · Beginner · Critical*

Persistent allocations include weights, gradients and optimizer state. Transient costs include activations, attention intermediates, output logits, communication buffers and kernel workspaces. I also account for allocator reserve and other processes. The peak can occur at the first optimizer step.

### 25.2 How does activation checkpointing work?

*Technical · Intermediate · Critical*

I keep selected intermediate states and recompute omitted forward operations during backward. This trades computation for lower activation memory. I check stochastic behavior and compare gradient correctness. Its savings depend on which layers are checkpointed and on sequence length.

### 25.3 Which changes would you test on a memory-limited GPU?

*Comparison & design · Advanced · Critical*

I first reduce microbatch size, then use accumulation to recover the effective batch. I check padding waste, sequence length, efficient attention and checkpointing. If persistent state dominates, I test adapters, quantization or sharding. I measure throughput after each change.

### 25.4 An out-of-memory error occurs only on long examples. What do you inspect?

*Troubleshooting · Advanced · Critical*

I log maximum padded length and valid tokens, inspect the attention implementation and estimate logits shaped by batch, length and vocabulary. I bucket by length and cap tokens per batch. I avoid silently truncating target answers to make the error disappear.

### 25.5 Why can reserved CUDA memory stay high after tensors are freed?

*Advanced follow-up · Expert · High*

PyTorch’s allocator can retain freed blocks for reuse. I compare allocated, reserved and peak allocated memory and inspect references to tensors that retain graphs. Emptying the cache can release unused blocks to other applications but cannot free live tensors.

### 25.6 Estimate ideal weight, training-state and cache storage.

*Python · Advanced · High*

I separate decimal GB for weights from binary GiB for the KV cache. The conventional two-byte cache stores keys and values for every layer and active sequence. Here replicas means concurrent equal-length cached sequences. The formula excludes padding, block rounding and metadata.

```python
def sizes(parameters, layers, kv_heads, width, tokens, replicas=1):
    return {"4bit_raw_GB":parameters*.5/1e9,
            "8bit_raw_GB":parameters/1e9,
            "bf16_raw_GB":parameters*2/1e9,
            "adam_example_GB":parameters*16/1e9,
            "kv_GiB":2*layers*kv_heads*width*tokens*replicas*2/2**30}
```

## 26. Distributed training

### 26.1 How do data, tensor and pipeline parallelism differ?

*Concept · Beginner · Critical*

Data parallelism processes different examples on replicated workers. Tensor parallelism splits computations inside layers. Pipeline parallelism partitions layers across stages and moves microbatches between them. I choose the combination based on memory, interconnect and utilization.

### 26.2 What do ZeRO stages partition?

*Technical · Intermediate · Critical*

Stage one partitions optimizer state, stage two also partitions gradients, and stage three also partitions parameters. Higher stages can reduce per-rank persistent memory but introduce communication and temporary gathers. I measure peak memory during forward, backward and saving.

### 26.3 When would you choose DDP, FSDP or model parallelism?

*Comparison & design · Advanced · Critical*

I use DDP when each replica fits and scaling is mainly about throughput. I consider fully sharded training when persistent state is the bottleneck. I add tensor or pipeline parallelism for models or layers that remain too large, considering the cost of collectives.

### 26.4 A multi-node run hangs at the first validation step. What do you inspect?

*Troubleshooting · Advanced · Critical*

I compare rank logs, dataloader lengths and collective order. One rank may enter a metric reduction while others skip it or a worker may have failed earlier. I reproduce with two ranks, add bounded diagnostics and make all required ranks participate in compatible operations.

### 26.5 How do you calculate the data-parallel degree on 64 GPUs?

*Advanced follow-up · Expert · High*

For a simple topology with tensor parallelism four and pipeline parallelism two, one model replica uses eight GPUs. That leaves eight data replicas. With microbatch two and four accumulation steps the global batch is 64 examples. I recompute this if additional parallel groups are introduced.

### 26.6 How would you troubleshoot a DeepSpeed ZeRO-3 checkpoint that will not load on one GPU?

*Framework · Advanced · High*

The training output can be distributed shards with optimizer state and parameters split across ranks. I identify whether I need a resumable training checkpoint or consolidated inference weights. I use the matching consolidation path with sufficient CPU memory or coordinated saving. For PEFT I also verify that the adapter is complete.

**Verification** — Reload from a separate process with the intended serving stack. Compare a known generation and account for temporary gather memory. [DeepSpeed reference](https://deepspeed.readthedocs.io/en/latest/zero3.html)

### 26.7 What does Hugging Face Accelerate change in a custom loop?

*Framework · Advanced · High*

I configure Accelerator, prepare the model, optimizer and data loader together, use accelerator.accumulate and accelerator.backward, then gather evaluation outputs with the appropriate helpers. Accelerate reduces device-specific plumbing. I still own data partitioning assumptions, correct token weighting and checkpoint behavior.

**Verification** — Compare a single-process baseline with two ranks and inspect duplicate validation examples and synchronized update counts. [Accelerate reference](https://huggingface.co/docs/accelerate/en/basic_tutorials/migration)

### 26.8 When would you select Megatron-LM over ordinary data parallelism?

*Framework · Advanced · High*

I use Megatron-LM and Megatron Core when model size or throughput requires planned tensor, pipeline, context or expert parallelism. I map communication-heavy groups to fast links and tune microbatches to reduce idle stages. The trade-offs include topology constraints, integration effort and checkpoint portability.

**Verification** — Profile collective time, stage imbalance and end-to-end useful tokens per second before increasing GPU count. [Megatron-LM reference](https://github.com/NVIDIA/Megatron-LM)

## 27. Model benchmarking and release

### 27.1 Which metrics should a fine-tuning benchmark include?

*Concept · Beginner · Critical*

I measure target quality, prior-task retention, safety, invalid outputs and abstention. For serving I track latency, throughput, memory, availability and cost per accepted result. I compare with the untuned base and a strong prompting or retrieval baseline.

### 27.2 How do you benchmark inference fairly?

*Technical · Intermediate · Critical*

I fix input and output distributions, concurrency, hardware, engine settings and decoding constraints. I separate startup, warmup, time to first token and inter-token latency. I report p50 and p95 with throughput and failure rate under stable load.

### 27.3 How would you choose between a hosted model and a self-hosted checkpoint?

*Comparison & design · Advanced · Critical*

I compare quality on permitted representative data, deployment rights, privacy, regional constraints and total cost. For self-hosting I include redundancy, idle capacity and support. I test the checkpoint after quantization using the actual serving runtime.

### 27.4 An offline winner loses in a production canary. What changed?

*Troubleshooting · Advanced · Critical*

I compare rendered tokens, chat template, adapter revision, quantization, retrieval and workload mix. I replay failures through both offline and production runtimes to locate the first difference. I roll back affected traffic if release gates fail while preserving sanitized evidence.

### 27.5 How do you decide whether a small gain is worth shipping?

*Advanced follow-up · Expert · High*

I evaluate paired outcomes on independent cases, estimate uncertainty by customer or document and consider the smallest useful improvement. I apply non-negotiable safety and retention gates separately. I approve only if quality and operating cost justify the release and a tested rollback is available.

# Fine-tuning lab

Tested locally with Python 3.14.3, PyTorch 2.15.0+cpu and Transformers 5.26.0. Use a fresh virtual environment with compatible PyTorch wheels. The scripts initialize small models locally, require no credentials or downloaded model weights, and use synthetic data. Run from this directory with assertions enabled.

```sh
python -m pip install -r requirements.txt
python train.py
python numerics.py
python transformers_lab.py
```

## Measured CPU results

The custom causal decoder uses ten token IDs. It first learns to echo two input symbols, then learns a sorting task. There are 12 training and four held-out combinations per task. The full update uses 90 steps and the rank-four output-head adapter uses 140 steps. These are deliberately small diagnostic runs with different budgets. They cannot rank methods for an enterprise workload.

| Model | Trainable parameters in stage | Sort validation loss | Sort exact / 4 | Echo exact / 4 |
|---|---:|---:|---:|---:|
| Base after echo | 9,450 | 3.5674 | 2 | 4 |
| Full SFT | 9,450 | 6.4288 | 0 | 0 |
| LoRA on output head | 168 | 3.0066 | 1 | 1 |

The original echo model can get already-sorted examples right by copying. The fully tuned model reached a printed training loss of 0.0000 while failing all held-out sorting cases. Both adapted variants lose earlier skills. Neither passes a sensible release gate. Repeat with more combinations, several seeds, matched budgets and retained-task examples. Select settings on a development split and add a separate final test before claiming generalization. Small numerical differences across devices and versions are expected.

train.py checks causal masking, frozen parameters, factor reload and merged logits. Its custom adapter illustrates the math and is not a PEFT checkpoint. The temporary checkpoint is removed when the exercise ends.

transformers_lab.py uses a randomly initialized one-layer GPT-2 configuration and the toy token IDs. Its training loss moved from 2.3048 to 0.0136 and reload reproduced validation logits. This checks the serialization path. Compare the unshifted label mask in this file with manual shifting in train.py. The library selected its default causal language-model loss.

numerics.py checks DPO, the clipped PPO surrogate, temperature-scaled distillation, symmetric fake quantization, memory estimation and LoRA parameter counts. Fake four-bit codes occupy int8 containers. This exercise does not implement packed GPU kernels. No GPU training, distributed cluster, production benchmark, real teacher endpoint or full preference-training run was performed.

## Optional single-GPU recipe

gpu_recipe.py is a syntax-checked, unexecuted example for a local, compatible Llama-style plain completion checkpoint with q_proj and v_proj. In a separate compatible CUDA environment install Transformers, Accelerate, PEFT, PyTorch and bitsandbytes for the four-bit path. It expects separate train and validation JSONL files with one object per line, such as `{"prompt":"Route a late parcel","answer":"shipping"}`. Group and deduplicate data before splitting. The template encodes the two parts separately by design. Use the checkpoint-specific chat template and verified masks for chat models.

```sh
python gpu_recipe.py ./base train.jsonl valid.jsonl ./runs/lora
python gpu_recipe.py ./base train.jsonl valid.jsonl ./runs/qlora --four-bit
```

This small-data example loads rows into memory, uses one example per step and saves inference adapters per epoch. It is not a resumable distributed trainer. Compare validation loss, generation quality and retention before choosing an epoch. Keep the original base revision and adapter configuration. GPU packages are deliberately separate from the CPU requirements.

## [train.py](tuning_lab/train.py)

```python
"""Offline CPU exercise. PyTorch only. Uses a toy vocabulary and random initialization."""
import copy, math, tempfile
from pathlib import Path
import torch
from torch import nn
from torch.nn import functional as F

torch.set_num_threads(1)
torch.manual_seed(27)
VOCAB = "pad bos red blue green amber sort echo sep eos".split()
PAD, BOS, RED, BLUE, GREEN, AMBER, SORT, ECHO, SEP, EOS = range(len(VOCAB))


def examples(task):
    # Split by input combination, never by individual tokens.
    rows = []
    for a in range(RED, AMBER+1):
        for b in range(RED, AMBER+1):
            target = [a,b] if task == ECHO else sorted([a,b])
            rows.append([BOS,task,a,b,SEP,*target,EOS])
    x = torch.tensor(rows)
    held = torch.tensor([i in (2,7,8,13) for i in range(len(rows))])
    return x[~held], x[held]


class Decoder(nn.Module):
    def __init__(self):
        super().__init__()
        self.word = nn.Embedding(10,32)
        self.pos = nn.Embedding(8,32)
        self.block = nn.TransformerEncoderLayer(32,4,64,dropout=0.,batch_first=True,
                                                norm_first=True)
        self.head = nn.Linear(32,10)
    def forward(self, ids):
        t = ids.size(1)
        h = self.word(ids) + self.pos(torch.arange(t))
        causal = torch.ones(t,t,dtype=torch.bool).triu(1)
        return self.head(self.block(h,src_mask=causal))


def loss(model, rows, response_only):
    # Position 4 (SEP) predicts the first answer token at position 5.
    logits = model(rows[:,:-1])
    labels = rows[:,1:].clone()
    if response_only:
        labels[:,:4] = -100
    return F.cross_entropy(logits.flatten(0,1),labels.flatten(),ignore_index=-100)


class Adapter(nn.Module):
    def __init__(self, base, rank=4, alpha=8):
        super().__init__()
        self.base = base
        self.a = nn.Linear(base.in_features,rank,bias=False)
        self.b = nn.Linear(rank,base.out_features,bias=False)
        nn.init.zeros_(self.b.weight)
        self.scale = alpha / rank
    def forward(self,x):
        return self.base(x) + self.scale * self.b(self.a(x))
    @torch.no_grad()
    def merge(self):
        layer = copy.deepcopy(self.base)
        layer.weight.add_(self.scale * self.b.weight @ self.a.weight)
        return layer


def fit(model, rows, steps, response_only=True):
    trainable = [p for p in model.parameters() if p.requires_grad]
    opt = torch.optim.AdamW(trainable,lr=.012,weight_decay=.01)
    model.train()
    before = loss(model,rows,response_only).item()
    for _ in range(steps):
        opt.zero_grad(set_to_none=True)
        value = loss(model,rows,response_only)
        if not torch.isfinite(value):
            raise ValueError("non-finite loss")
        value.backward()
        nn.utils.clip_grad_norm_(trainable,1.)
        opt.step()
    after = loss(model,rows,response_only).item()
    print(f"{sum(p.numel() for p in trainable)} trainable | loss {before:.4f} -> {after:.4f}")
    assert after < before


@torch.no_grad()
def measure(model, rows):
    model.eval()
    out = rows[:,:5]
    for _ in range(3):
        token = model(out)[:,-1].argmax(-1,keepdim=True)
        out = torch.cat([out,token],dim=1)
    return round(loss(model,rows,True).item(),4), int((out==rows).all(1).sum())


def main():
    echo, old = examples(ECHO)
    train, valid = examples(SORT)
    base = Decoder()
    print("Toy causal pretraining on echo rows")
    fit(base,echo,100,False)
    full = copy.deepcopy(base)
    print("Full response-only SFT")
    fit(full,train,90)
    tuned = copy.deepcopy(base).requires_grad_(False)
    tuned.head = Adapter(tuned.head)
    assert torch.allclose(tuned(train),base(train))
    frozen = {n:p.detach().clone() for n,p in tuned.named_parameters() if not p.requires_grad}
    print("Rank-4 output-head LoRA")
    fit(tuned,train,140)
    for n,p in tuned.named_parameters():
        if n in frozen:
            assert torch.equal(p,frozen[n])
    # Serialize just the factors. The matching base and scaling are required.
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder)/"adapter.pt"
        torch.save({"a":tuned.head.a.weight.detach(),"b":tuned.head.b.weight.detach()},path)
        state = torch.load(path,weights_only=True)
        restored = copy.deepcopy(base)
        restored.head = Adapter(restored.head)
        with torch.no_grad():
            restored.head.a.weight.copy_(state["a"])
            restored.head.b.weight.copy_(state["b"])
        assert torch.allclose(tuned(valid),restored(valid))
        restored.head = restored.head.merge()
        torch.testing.assert_close(tuned(valid),restored(valid),rtol=1e-4,atol=1e-5)
    # Changing a future target must not affect prefix scores.
    changed = train.clone()
    changed[:,5:] = PAD
    torch.testing.assert_close(base(train)[:,:5],base(changed)[:,:5])
    print("Validation (response loss, exact matches out of four)")
    for tag,model in [("base",base),("full",full),("adapter",tuned)]:
        print(tag,"sort",measure(model,valid),"echo",measure(model,old))
    print("Frozen weights, causal masking, adapter reload and merge checks passed.")


if __name__=="__main__":
    main()
```

## [transformers_lab.py](tuning_lab/transformers_lab.py)

```python
"""Offline Transformers integration using the toy integer vocabulary from train.py."""
import tempfile
import torch
from transformers import GPT2Config, GPT2LMHeadModel
from train import examples, SORT, PAD, BOS, EOS


def main():
    torch.manual_seed(17)
    train, valid = examples(SORT)
    config = GPT2Config(vocab_size=10,n_positions=8,n_embd=32,n_layer=1,n_head=4,
                        bos_token_id=BOS,eos_token_id=EOS,pad_token_id=PAD,
                        resid_pdrop=0.,attn_pdrop=0.,embd_pdrop=0.)
    model = GPT2LMHeadModel(config)
    labels = train.clone()
    # Transformers shifts inside the model, so mask the first five ORIGINAL positions.
    labels[:,:5] = -100
    opt = torch.optim.AdamW(model.parameters(),lr=.006)
    model.train()
    losses = []
    for step in range(40):
        opt.zero_grad(set_to_none=True)
        out = model(input_ids=train,labels=labels,use_cache=False)
        assert torch.isfinite(out.loss)
        losses.append(out.loss.item())
        out.loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(),1.)
        opt.step()
    assert losses[-1] < losses[0]
    model.eval()
    with tempfile.TemporaryDirectory() as folder, torch.no_grad():
        model.save_pretrained(folder)
        restored = GPT2LMHeadModel.from_pretrained(folder,local_files_only=True).eval()
        expected = model(input_ids=valid).logits
        actual = restored(input_ids=valid).logits
        torch.testing.assert_close(actual,expected)
        print("Loss first and last",losses[0],losses[-1])
        print("Restored Transformers checkpoint matches validation logits")


if __name__=="__main__":
    main()
```

## [numerics.py](tuning_lab/numerics.py)

```python
"""Small numerical checks for alignment, quantization and sizing. PyTorch CPU."""
import torch
from torch.nn import functional as F


def dpo(policy, reference, beta=.1):
    # Last axis is [chosen, rejected], each a sum of response log probabilities.
    margin = policy - reference.detach()
    return -F.logsigmoid(beta * (margin[...,0]-margin[...,1])).mean()


def ppo_loss(new_logp, old_logp, advantages, eps=.2):
    ratio = (new_logp - old_logp.detach()).exp()
    a = advantages.detach()
    return -torch.minimum(ratio*a, ratio.clamp(1-eps,1+eps)*a).mean()


def distill(student, teacher, labels, temperature=2., soft_weight=.6):
    # Inputs are valid token rows with a shared vocabulary, no padding.
    t = temperature
    kl = F.kl_div(F.log_softmax(student/t,dim=-1),
                  F.softmax(teacher.detach()/t,dim=-1),reduction="batchmean")
    return soft_weight*t*t*kl + (1-soft_weight)*F.cross_entropy(student,labels)


def simulate(weights, bits):
    # Per-row symmetric fake quantization. Uses int8 containers even for four bits.
    if bits not in (4,8):
        raise ValueError("expected 4 or 8")
    limit = 2**(bits-1)-1
    peak = weights.abs().amax(dim=-1,keepdim=True)
    scale = torch.where(peak>0,peak/limit,torch.ones_like(peak))
    codes = (weights/scale).round().clamp(-limit,limit).to(torch.int8)
    return codes, scale, codes.float()*scale


def sizes(parameters, layers, kv_heads, width, tokens, replicas=1):
    return {"4bit_raw_GB":parameters*.5/1e9,
            "8bit_raw_GB":parameters/1e9,
            "bf16_raw_GB":parameters*2/1e9,
            "adam_example_GB":parameters*16/1e9,
            "kv_GiB":2*layers*kv_heads*width*tokens*replicas*2/2**30}


def allocation(rank, dims):
    return sum(rank*(din+dout) for din,dout in dims)


if __name__=="__main__":
    scores = torch.tensor([[-2.,-3.]])
    torch.testing.assert_close(dpo(scores,scores),torch.log(torch.tensor(2.)))
    assert dpo(torch.tensor([[-1.,-5.]]),scores)<dpo(scores,scores)
    torch.testing.assert_close(ppo_loss(torch.log(torch.tensor([1.5,.5])),
        torch.zeros(2),torch.tensor([2.,-2.])),torch.tensor(-.4))
    s = torch.tensor([[.5,1.]],requires_grad=True)
    teacher = torch.tensor([[1.,2.]],requires_grad=True)
    distill(s,teacher,torch.tensor([1])).backward()
    assert s.grad.isfinite().all() and teacher.grad is None
    w = torch.tensor([[0.,.1,.4,-1.],[0.,0.,0.,0.]])
    for bits in (4,8):
        q,scale,deq = simulate(w,bits)
        assert torch.all((deq-w).abs()<=scale/2+1e-6)
        print(bits,"bit simulated MSE",float((deq-w).square().mean()))
    assert allocation(8,[(4096,4096)])==65536
    result=sizes(7_000_000_000,32,8,128,8192)
    assert result["kv_GiB"]==1 and result["adam_example_GB"]==112
    print(result)
    print("All six numerical exercises passed")
```

## [gpu_recipe.py](tuning_lab/gpu_recipe.py)

```python
"""Illustrative single-GPU LoRA / QLoRA recipe. Requires compatible additional packages.
Inputs: local Llama-style checkpoint and reviewed JSONL with prompt and answer strings.
Plain completion template only. Do not reuse this template for chat checkpoints.
"""
import argparse, json, torch
from torch.utils.data import DataLoader
from transformers import AutoTokenizer, AutoModelForCausalLM, BitsAndBytesConfig
from peft import LoraConfig, get_peft_model, prepare_model_for_kbit_training


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("base")
    parser.add_argument("train")
    parser.add_argument("valid")
    parser.add_argument("output")
    parser.add_argument("--four-bit",action="store_true")
    args = parser.parse_args()
    if not torch.cuda.is_available() or not torch.cuda.is_bf16_supported():
        raise RuntimeError("Example requires a BF16-capable CUDA GPU")
    tok = AutoTokenizer.from_pretrained(args.base,local_files_only=True)
    if tok.eos_token_id is None:
        raise ValueError("No EOS token")
    cfg = {}
    if args.four_bit:
        cfg["quantization_config"] = BitsAndBytesConfig(load_in_4bit=True,
            bnb_4bit_quant_type="nf4", bnb_4bit_use_double_quant=True,
            bnb_4bit_compute_dtype=torch.bfloat16)
    model = AutoModelForCausalLM.from_pretrained(args.base,local_files_only=True,
            dtype=torch.bfloat16,device_map={"":0},**cfg)
    model.config.use_cache = False
    if args.four_bit:
        model = prepare_model_for_kbit_training(model,use_gradient_checkpointing=True)
    model = get_peft_model(model,LoraConfig(task_type="CAUSAL_LM",r=8,lora_alpha=16,
                              lora_dropout=.05,target_modules=["q_proj","v_proj"]))
    model.print_trainable_parameters()

    def read(path):
        rows = []
        with open(path,encoding="utf8") as f:
            for line in f:
                item=json.loads(line)
                prompt=item["prompt"].strip()
                answer=item["answer"].strip()
                if not prompt or not answer:
                    raise ValueError("empty example")
                prefix=tok.encode(prompt+"\nAnswer:",add_special_tokens=False)
                if tok.bos_token_id is not None:
                    prefix=[tok.bos_token_id]+prefix
                reply=tok.encode(" "+answer,add_special_tokens=False)+[tok.eos_token_id]
                if len(prefix)+len(reply)>1024:
                    raise ValueError("split or review long examples")
                rows.append(dict(input_ids=torch.tensor(prefix+reply),
                                 labels=torch.tensor([-100]*len(prefix)+reply)))
        if not rows:
            raise ValueError("empty split")
        return rows

    train,valid=read(args.train),read(args.valid)
    opt=torch.optim.AdamW((p for p in model.parameters() if p.requires_grad),lr=1e-4)
    torch.cuda.reset_peak_memory_stats()
    for epoch in range(2):
        model.train()
        for batch in DataLoader(train,batch_size=1,shuffle=True):
            opt.zero_grad(set_to_none=True)
            loss=model(**{k:v.cuda() for k,v in batch.items()}).loss
            if not torch.isfinite(loss):
                raise ValueError("nonfinite loss")
            loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(),1.)
            opt.step()
        model.eval()
        total=count=0
        with torch.no_grad():
            for batch in DataLoader(valid,batch_size=1):
                n=int((batch["labels"]!=-100).sum())
                loss=model(**{k:v.cuda() for k,v in batch.items()}).loss
                total+=loss.item()*n
                count+=n
        print(epoch,"validation NLL",total/count,"peak allocated GiB",
              torch.cuda.max_memory_allocated()/2**30)
        folder=f"{args.output}/epoch-{epoch}"
        model.save_pretrained(folder)
        tok.save_pretrained(folder)


if __name__=="__main__":
    main()
```

## Primary sources

- [Transformers](https://huggingface.co/docs/transformers/en/training)
- [PEFT](https://huggingface.co/docs/peft/en/developer_guides/lora)
- [TRL](https://huggingface.co/docs/trl/en/sft_trainer)
- [bitsandbytes](https://huggingface.co/docs/transformers/en/quantization/bitsandbytes)
- [Unsloth](https://unsloth.ai/docs/get-started/fine-tuning-llms-guide/lora-hyperparameters-guide)
- [Axolotl](https://docs.axolotl.ai/docs/getting-started.html)
- [DeepSpeed](https://deepspeed.readthedocs.io/en/latest/zero3.html)
- [Accelerate](https://huggingface.co/docs/accelerate/en/basic_tutorials/migration)
- [Megatron-LM](https://github.com/NVIDIA/Megatron-LM)
- [RLHF](https://arxiv.org/abs/2203.02155)
- [DPO](https://arxiv.org/abs/2305.18290)
- [PPO](https://arxiv.org/abs/1707.06347)
- [LoRA](https://arxiv.org/abs/2106.09685)
- [QLoRA](https://arxiv.org/abs/2305.14314)
- [GPTQ](https://arxiv.org/abs/2210.17323)
- [AWQ](https://arxiv.org/abs/2306.00978)
- [GGUF](https://github.com/ggml-org/ggml/blob/master/docs/gguf.md)
- [Distillation](https://arxiv.org/abs/1503.02531)
- [SparseGPT](https://arxiv.org/abs/2301.00774)
- [PyTorch CUDA](https://docs.pytorch.org/docs/main/notes/cuda.html)
