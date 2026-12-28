# Generative AI and LLM engineering • Interview bank

For engineers with five years of software experience. Each of the 25 topics has seven interview prompts. Topic numbers follow the requested list. Domain references point to the approved master syllabus. Difficulty and priority apply to individual questions. Start with Critical, add High for breadth and use Medium for specialist practice.

Try answering aloud before revealing the sample. Explain the mechanism, give an example and name one failure mode or measurement. For design questions, state assumptions before choosing a solution. Use your own project evidence when discussing experience.

Python examples use the standard library on Python 3.10 or newer. Run python LLM-exercises.py with assertions enabled. Exercise 22 uses fake clients. For a live integration, inject an authenticated OpenAI, Anthropic or google.genai client and a supported model ID. Review current provider contracts before deployment. All cost examples are illustrative.

## Topic index

1. AI, ML and deep learning
2. Neural networks and NLP
3. Transformer architecture
4. Encoder, decoder and encoder-decoder
5. Self-attention and multi-head attention
6. Positional information
7. Tokenization and BPE
8. Word, sentence and contextual embeddings
9. LLM architecture and internal working
10. Pretraining and post-training
11. Instruction tuning
12. Supervised fine-tuning
13. RLHF, DPO and PPO
14. Logits and softmax
15. Temperature, top-k and top-p
16. Context windows and token management
17. LLM inference and generation
18. Model selection and routing
19. Multimodal LLMs
20. Image, audio and video generation
21. Open-source, open-weight and proprietary models
22. LLM API integration
23. Structured output and JSON generation
24. Function calling and tool calling
25. Hallucinations and model limitations

## 1. AI, ML and deep learning

Master syllabus domains 1

### 1.1 What distinguishes AI, machine learning and deep learning?

*Conceptual · Beginner · High*

AI includes systems that search, reason or act. Machine learning fits patterns from examples. Deep learning uses layers of learned representations. A support system can combine a fixed eligibility rule, a learned urgency score and a neural reply generator.

### 1.2 How does a model learn from errors?

*Technical · Intermediate · Critical*

A loss puts a number on the gap between prediction and target. An optimizer uses gradients to adjust parameters. I track validation loss separately because a falling training loss can mean the model is memorizing examples.

### 1.3 When would you use supervised, unsupervised or reinforcement learning?

*Comparison · Intermediate · Critical*

I use labeled tickets to predict departments, cluster unlabeled tickets to discover themes, and consider reinforcement learning when a sequence of decisions affects later rewards. I would first check whether a simpler supervised policy meets the goal without risky exploration.

### 1.4 How would you design a reliable training and evaluation split?

*Architecture · Advanced · Critical*

I group related records by customer or document, reserve later periods for time-sensitive tasks and fit preprocessing only on training data. I tune on validation data and keep a final test set untouched. That approximates what the service will actually see.

### 1.5 A classifier is 99% accurate but misses nearly every urgent ticket. What happened?

*Scenario · Advanced · Critical*

If only one in a hundred tickets is urgent, predicting normal every time gives 99% accuracy. I examine urgent-class recall, precision and the confusion matrix. I set a threshold against missed-case cost and reviewer capacity, then monitor each customer segment.

### 1.6 Compute precision and recall from confusion counts.

*Coding · Intermediate · Critical*

I divide true positives by predicted positives for precision and by actual positives for recall. I return None when a denominator is zero so missing evidence is visible.

```python
def scores(tp, fp, fn):
    if min(tp, fp, fn) < 0:
        raise ValueError("negative count")
    return (tp / (tp + fp) if tp + fp else None,
            tp / (tp + fn) if tp + fn else None)

assert scores(8, 2, 8) == (0.8, 0.5)
assert scores(0, 0, 0) == (None, None)
```

### 1.7 How would you detect leakage from a feature computed after prediction time?

*Advanced · Expert · High*

I reconstruct each feature using only events available at the decision timestamp. A ticket’s final resolution time is an obvious leak, but a daily aggregate computed at midnight can also contain future data. I compare offline and online feature values for historical requests and rerun evaluation with point-in-time joins.

## 2. Neural networks and NLP

Master syllabus domains 1,3

### 2.1 What does a neuron contribute to a network?

*Conceptual · Beginner · High*

It takes a weighted sum of its inputs, adds a bias and usually applies a nonlinear function. Stacking only linear transformations still gives a linear transformation. Nonlinearity lets the model learn interactions such as how negation changes sentiment.

### 2.2 How does backpropagation work through several layers?

*Technical · Intermediate · Critical*

I start with the derivative of the loss at the output and apply the chain rule backward. Each layer receives a gradient and contributes gradients for its parameters. Backpropagation computes those gradients. An optimizer such as AdamW applies the update.

### 2.3 How do bag-of-words, CNNs, recurrent networks and transformers handle text differently?

*Comparison · Intermediate · Critical*

A bag of words loses order. A CNN detects nearby patterns. A recurrent network updates a state one step at a time. A transformer connects tokens through attention. I would benchmark a cheap lexical model first for short, repetitive ticket labels.

### 2.4 How would you build an entity extraction pipeline?

*Architecture · Advanced · Critical*

I define entity boundaries, keep original text offsets and align subword tokens with labels. A token classifier can mark beginning, inside and outside positions. I merge spans, validate types and score exact span matches because token accuracy can hide broken names.

### 2.5 Training loss suddenly becomes nonfinite. How do you isolate the cause?

*Scenario · Advanced · Critical*

I save the failing batch and check input ranges, empty labels and invalid masks. I replay in full precision and inspect activations and gradient norms layer by layer. I fix invalid operations first, then consider a lower learning rate or gradient clipping.

### 2.6 Implement one gradient step for a linear neuron.

*Coding · Intermediate · Critical*

For half the squared error, the weight gradient is prediction error times input. I update the weight and bias from the same prediction so both gradients describe the same state.

```python
def train_step(x, y, w, b, rate):
    error = w * x + b - y
    return w - rate * error * x, b - rate * error

assert train_step(2, 3, 1, 0, 0.5) == (2, 0.5)
```

### 2.7 Why can vanishing gradients persist even with a low learning rate?

*Advanced · Expert · High*

The backward pass multiplies many derivatives. Repeated small factors can shrink early-layer gradients before the learning rate is applied. I compare gradient norms across depth, check activation saturation and test initialization, residual paths and normalization. Simply lowering the learning rate can make those tiny updates even smaller.

## 3. Transformer architecture

Master syllabus domains 3

### 3.1 What happens inside a transformer block?

*Conceptual · Beginner · Critical*

Attention mixes information across positions. A feed-forward network transforms each position separately using shared weights. Residual paths carry the input forward and normalization controls activation scale. Repeating the block builds increasingly context-sensitive representations.

### 3.2 Trace a batch of two 128-token sequences through a 768-wide block.

*Technical · Intermediate · Critical*

The embedding tensor is 2 by 128 by 768. With 12 equal heads, each head has 64 features and produces 128 by 128 attention scores per example. Concatenating heads and projecting restores width 768 so the residual addition works.

### 3.3 How do pre-norm and post-norm blocks differ?

*Comparison · Intermediate · Critical*

Pre-norm normalizes the input to each sublayer before adding its output to the residual stream. Post-norm normalizes the sum afterward. Pre-norm often makes deep training easier. Changing the order in a pretrained checkpoint changes its function and requires validation.

### 3.4 How would you reduce memory for long-sequence training?

*Architecture · Advanced · Critical*

I first identify whether activations, optimizer state or attention matrices dominate. I can recompute activations during backward, shard optimizer state or use tiled attention that avoids storing the full score matrix. Each option changes compute or communication costs.

### 3.5 A batched transformer disagrees with single-example inference. What do you inspect?

*Scenario · Advanced · Critical*

I disable dropout, compare token IDs and check padding masks, position IDs and the location used for the final logits. I compare the first differing layer with a numerical tolerance. A common bug is reading a padded position for shorter examples.

### 3.6 Implement a pre-normalized residual sublayer for one token.

*Coding · Advanced · Critical*

I normalize across features, call the supplied transformation and add its result to the original vector. This example omits learned scale, bias and dropout. A full transformer also needs attention across positions.

```python
def residual(x, transform):
    mean = sum(x) / len(x)
    var = sum((v - mean)**2 for v in x) / len(x)
    y = transform([(v - mean) / (var + 1e-5)**0.5 for v in x])
    return [a + b for a, b in zip(x, y, strict=True)]

assert residual([3, 3], lambda z: z) == [3, 3]
```

### 3.7 How can FlashAttention reduce memory traffic while preserving dense attention?

*Advanced · Expert · High*

It processes blocks of queries, keys and values in fast memory. For each row it carries a running maximum, normalization sum and weighted output, rescaling when the maximum changes. It avoids writing the full attention matrix to device memory. Dense pairwise work still grows quadratically with sequence length.

## 4. Encoder, decoder and encoder-decoder

Master syllabus domains 3

### 4.1 What does an encoder produce?

*Conceptual · Beginner · Critical*

A typical text encoder lets each real token attend to tokens on both sides and returns one contextual vector per position. I can classify each position for entity recognition or pool the sequence for a document-level prediction.

### 4.2 How does an encoder-decoder generate translations?

*Technical · Intermediate · Critical*

The encoder processes the source once. Each decoder layer can use masked self-attention over the target prefix and cross-attention over source representations. In cross-attention, queries come from the decoder and keys and values come from the encoder.

### 4.3 How do BERT, GPT and T5 illustrate different architectures?

*Comparison · Intermediate · Critical*

BERT is an encoder trained with masked-token prediction. GPT-style decoders predict the next token from a prefix. T5 encodes input and decodes output, originally learning to reconstruct missing spans. Their training objectives help explain their different interfaces.

### 4.4 Which topology would you choose for a multilingual support platform?

*Architecture · Advanced · Critical*

I would benchmark an encoder for routing, an encoder-decoder for translation and a decoder-only model for free-form replies. I would consolidate services if one model meets all latency and quality targets. Three specialized deployments add operational cost.

### 4.5 Why does a decoder score well in training but repeat errors during generation?

*Scenario · Advanced · Critical*

During teacher forcing it sees correct previous tokens. At inference its own mistakes become future inputs. I check for target leakage and incorrect shifting first, then evaluate full generated sequences and add recovery examples for common bad prefixes.

### 4.6 Construct a decoder mask and a cross-attention mask.

*Coding · Intermediate · Critical*

Decoder queries may read through their own position. Cross-attention can read every valid source position. True means allowed in this example. I check the convention expected by the actual library.

```python
def masks(target_len, source_valid):
    causal = [[j <= i for j in range(target_len)]
              for i in range(target_len)]
    cross = [list(source_valid) for _ in range(target_len)]
    return causal, cross

assert masks(2, [True, False]) == (
    [[True, False], [True, True]], [[True, False], [True, False]])
```

### 4.7 How does source length affect encoder-decoder versus decoder-only work?

*Advanced · Expert · High*

For source length S and target length T, a full encoder uses roughly S squared attention pairs and cross-attention adds S times T. A causal decoder-only model uses a triangular pattern over S plus T positions. I also account for layer counts, cache reuse and optimized kernels before predicting latency.

## 5. Self-attention and multi-head attention

Master syllabus domains 3

### 5.1 What are queries, keys and values?

*Conceptual · Beginner · Critical*

A query represents what a position needs, a key describes what another position offers and a value carries the information to mix. The model learns all three projections. In a sentence about a delivery, a pronoun can draw information from the package description.

### 5.2 Why divide attention scores by the square root of the key dimension?

*Technical · Intermediate · Critical*

For independent unit-variance components, a dot product of d terms has variance near d. Dividing by the square root of d stabilizes its scale. Otherwise softmax can become sharply peaked early in training and give weak gradients.

### 5.3 How do multi-head, grouped-query and multi-query attention differ?

*Comparison · Intermediate · Critical*

Standard multi-head attention gives each query head its own key and value heads. Grouped-query attention shares them within groups. Multi-query attention shares one pair across all query heads. Sharing reduces cached state, but quality and kernel performance need measurement.

### 5.4 How would you implement causal attention safely?

*Architecture · Advanced · Critical*

I multiply queries by transposed keys, scale the scores and mask future and padded keys before row-wise softmax. I multiply the resulting weights by values. I handle fully masked rows explicitly because normalizing all negative infinities can produce invalid numbers.

### 5.5 A model appears to see future words during training. How do you prove it?

*Scenario · Advanced · Critical*

I make two inputs identical through a chosen position and change only the suffix. In evaluation mode the earlier logits should agree within tolerance. If they differ, I inspect mask direction, packed sequence boundaries and any preprocessing that uses future labels.

### 5.6 Compute one attention head for one query with a key mask.

*Coding · Advanced · Critical*

I filter masked keys, compute scaled dot products and normalize after subtracting the maximum. A fully masked query raises an error here so an upstream mask bug cannot pass silently.

```python
from math import exp, sqrt

def attend(q, keys, values, allowed):
    pairs = [(sum(a*b for a, b in zip(q, k, strict=True))
              / sqrt(len(q)), v)
             for k, v, ok in zip(keys, values, allowed, strict=True) if ok]
    if not pairs:
        raise ValueError("no valid keys")
    peak = max(s for s, _ in pairs)
    weights = [exp(s - peak) for s, _ in pairs]
    columns = zip(*(v for _, v in pairs), strict=True)
    return [sum(w*x for w, x in zip(weights, col)) / sum(weights)
            for col in columns]

assert attend([1], [[1], [9]], [[3], [7]], [True, False]) == [3]
assert attend([1], [[1], [1]], [[3], [7]], [True, True]) == [5]
```

### 5.7 Can eight attention heads be replaced by one wider head without changing behavior?

*Advanced · Expert · High*

Generally no. Each head normalizes its own attention distribution, so one can focus on a nearby modifier while another follows a distant reference. A single wider head shares one distribution across value channels. Matching the total width does not reproduce those independent softmax operations.

## 6. Positional information

Master syllabus domains 3

### 6.1 Why does attention need position information?

*Conceptual · Beginner · High*

Unmasked self-attention without positional signals treats a permutation as the same rearrangement of its outputs. Word order changes meaning in sentences like “dogs chase cats.” Positions let the network distinguish order and distance. Causal masks also impose an ordering constraint.

### 6.2 How does rotary position embedding work?

*Technical · Intermediate · High*

RoPE rotates pairs of query and key coordinates by angles determined by position and frequency. Their dot product then depends on the difference between rotation angles. This gives the score relative-position information without appending a position vector to every value.

### 6.3 How do learned absolute positions, sinusoids and ALiBi compare?

*Comparison · Intermediate · High*

Learned tables fit a fixed range. Sinusoids use deterministic frequencies that can be evaluated at new positions. ALiBi adds a head-specific distance penalty to attention scores. Being able to calculate a position beyond training length does not guarantee good predictions there.

### 6.4 How would you extend a model to longer inputs?

*Architecture · Advanced · High*

I would check its positional method and supported scaling scheme, estimate cache memory and evaluate longer sequences before changing limits. Position interpolation or frequency scaling may need continued training. I test short prompts too because extending range can hurt existing behavior.

### 6.5 Generation breaks only when the KV cache is enabled. What could cause it?

*Scenario · Advanced · High*

I compare cached and uncached logits one step at a time. A new token may be assigned position zero instead of its actual offset, or a stored key may be rotated twice. I also check left padding and position handling after cache eviction.

### 6.6 Rotate a pair of coordinates as in RoPE.

*Coding · Intermediate · High*

I apply a two-dimensional rotation using position times frequency. Rotation preserves length. In a full model I apply this to the configured query and key pairs with their respective frequencies.

```python
from math import sin, cos, pi, isclose

def rotate(x, y, pos, freq):
    a = pos * freq
    return x*cos(a) - y*sin(a), x*sin(a) + y*cos(a)

x, y = rotate(1, 0, 1, pi/2)
assert isclose(x, 0, abs_tol=1e-9) and isclose(y, 1)
```

### 6.7 Why does shifting both RoPE positions by the same offset leave their attention dot product unchanged?

*Advanced · Expert · Medium*

The transpose of a rotation reverses its angle. In a rotated query-key dot product, the two rotations combine into one by the difference of their angles. A shared offset cancels for fixed frequencies. I test individual scores because other position-dependent operations can still change the full model output.

## 7. Tokenization and BPE

Master syllabus domains 3

### 7.1 What is a token and why does it matter for cost?

*Conceptual · Beginner · Critical*

A token is a vocabulary unit such as a word fragment, punctuation mark or byte sequence. Models process token IDs. Two strings with the same character count can cost different amounts, so I estimate workload using the actual tokenizer and message format.

### 7.2 How is a byte-pair encoding vocabulary trained?

*Technical · Intermediate · Critical*

I start with base symbols, count adjacent pairs within allowed boundaries, merge a frequent pair and repeat. The ordered merges define how new text is segmented. At inference I apply learned merge ranks, without relearning frequencies from the user request.

### 7.3 How do BPE, WordPiece and unigram segmentation differ?

*Comparison · Intermediate · Critical*

BPE learns ordered merges. WordPiece commonly uses longest matching vocabulary pieces during encoding. A unigram tokenizer scores candidate segmentations using piece probabilities. I compare coverage, sequence length and alignment on the target language before selecting a tokenizer for training.

### 7.4 How would you process multilingual text without corrupting source citations?

*Architecture · Advanced · Critical*

I preserve the original text and maintain mappings through normalization and tokenization. I chunk at valid text boundaries, retain source spans and test accents, emoji and mixed scripts. Byte offsets and character indexes must be converted deliberately.

### 7.5 An API migration increases token usage by 40%. How do you explain it?

*Scenario · Advanced · Critical*

I replay identical requests and compare token counts for text, role markers, tool definitions and output separately. Different vocabularies may split product codes more aggressively. I use provider usage records to reconcile estimates before shortening any instructions.

### 7.6 Implement one BPE training merge.

*Coding · Intermediate · Critical*

I count adjacent symbols and merge nonoverlapping occurrences of the most frequent pair from left to right. This demonstrates one sequence. A production trainer aggregates counts over the corpus while respecting boundaries.

```python
from collections import Counter

def merge_once(symbols):
    counts = Counter(zip(symbols, symbols[1:]))
    if not counts:
        return list(symbols)
    pair = counts.most_common(1)[0][0]
    i, result = 0, []
    while i < len(symbols):
        if tuple(symbols[i:i+2]) == pair:
            result.append(''.join(pair))
            i += 2
        else:
            result.append(symbols[i])
            i += 1
    return result

assert merge_once('ababa') == ['ab', 'ab', 'a']
assert merge_once('aaa') == ['aa', 'a']
```

### 7.7 Why can tokenizing a prompt and completion separately produce wrong SFT labels?

*Advanced · Expert · High*

A tokenizer may merge characters across the join, particularly around whitespace. Counting prompt tokens separately can shift the first supervised label. I use template-provided assistant masks or verify boundaries on the complete serialized sequence and inspect examples containing punctuation and multiple languages.

## 8. Word, sentence and contextual embeddings

Master syllabus domains 3,6

### 8.1 How does a word embedding capture meaning?

*Conceptual · Beginner · Critical*

Training gives words with similar contexts related vectors. A static embedding assigns one vector to a word type, so “bank” mixes financial and river meanings. A contextual model produces different vectors depending on the surrounding sentence.

### 8.2 How are sentence embeddings trained for retrieval?

*Technical · Intermediate · Critical*

A common approach encodes a query and relevant passage separately and increases their similarity relative to negatives. Hard negatives teach fine distinctions. I check for false negatives because two different passages may both correctly answer the same query.

### 8.3 When are cosine similarity, dot product and Euclidean distance equivalent for ranking?

*Comparison · Intermediate · Critical*

For unit vectors, cosine equals the dot product and squared Euclidean distance is two minus twice that value. Rankings then agree after reversing distance order. With unnormalized vectors, magnitude affects dot products and can change the ranking.

### 8.4 How would you build a high-quality semantic search service?

*Architecture · Advanced · Critical*

I encode documents offline and queries online with compatible models and prefixes. A vector index retrieves candidates, then a cross-encoder jointly scores the best pairs. I measure recall before reranking because a reranker cannot rescue omitted documents.

### 8.5 Search quality collapses after changing embedding models. Both have 768 dimensions. Why?

*Scenario · Advanced · Critical*

Equal dimensions only guarantee compatible shapes. The learned coordinate systems may differ. I check model revisions, pooling and normalization, rebuild a separate index with the new encoder and compare judged queries before switching traffic.

### 8.6 Implement cosine similarity with input checks.

*Coding · Intermediate · Critical*

I normalize the dot product by both lengths. I reject zero vectors and unequal dimensions because quietly scoring malformed embeddings can make a broken index look healthy.

```python
from math import hypot, isclose

def cosine(a, b):
    denom = hypot(*a) * hypot(*b)
    if not denom:
        raise ValueError("zero vector")
    return sum(x*y for x, y in zip(a, b, strict=True)) / denom

assert isclose(cosine([1, 2], [2, 4]), 1)
assert cosine([1, 0], [0, 1]) == 0
```

### 8.7 How would you separate approximate-index errors from embedding errors?

*Advanced · Expert · High*

I compute exact nearest neighbors for a sample using the same vectors, filters and distance metric. I compare approximate results with that exact list and independently compare the exact list with human relevance judgments. Poor agreement with exact search points to index settings. Poor exact relevance points to representation or data issues.

## 9. LLM architecture and internal working

Master syllabus domains 2,3

### 9.1 Walk through a decoder-only LLM from text to a generated word.

*Conceptual · Beginner · Critical*

A tokenizer maps the prompt to IDs. The model looks up vectors and passes them through causal transformer layers. The final position is projected to one score per vocabulary entry. A decoding rule selects a token and the process repeats until a stop condition.

### 9.2 What does the language modeling head do?

*Technical · Intermediate · Critical*

It maps a hidden vector of width d to vocabulary-sized logits. Some models reuse the input embedding weights for this projection. Weight tying saves parameters. During generation I usually need only the latest position’s logits, while training uses many positions.

### 9.3 How does a mixture-of-experts model differ from a dense model?

*Comparison · Intermediate · Critical*

A dense feed-forward block applies the same weights to every token. A sparse router selects a few experts per token and combines their outputs. Active computation can be lower than total parameter count suggests, but storing and communicating expert weights still costs memory and time.

### 9.4 How would you size an inference server for an eight-billion-parameter model?

*Architecture · Advanced · Critical*

At two bytes per parameter, weights alone need about 16 decimal GB. I add cache space for concurrent sequences, temporary buffers and runtime overhead. I benchmark actual prompt lengths and reserve headroom because a model that loads can still fail under traffic.

### 9.5 A sparse model slows down only for one workload. What would you measure?

*Scenario · Advanced · Critical*

I compare per-expert token counts, device utilization, communication time and queue depth across workloads. A routing imbalance can overload one device while others wait. I test different batches or expert placement and check output quality before changing routing.

### 9.6 Implement a bounded greedy generation loop.

*Coding · Intermediate · Critical*

I call a function returning next-token scores, append the best ID and stop at an end token or limit. This teaching loop recomputes the prefix. A serving runtime should reuse cached state.

```python
def generate(prompt, next_scores, eos, limit):
    ids = list(prompt)
    for _ in range(limit):
        logits = next_scores(ids)
        token = max(range(len(logits)), key=logits.__getitem__)
        if token == eos:
            return ids, "eos"
        ids.append(token)
    return ids, "limit"

assert generate([0], lambda s: [1, 2] if len(s)==1 else [2, 1],
                0, 4) == ([0, 1], "eos")
assert generate([0], lambda s: [0, 1], 0, 2)[1] == "limit"
```

### 9.7 Why can the vocabulary projection dominate memory for long training batches?

*Advanced · Expert · High*

A full logit tensor has batch times length times vocabulary entries. Two sequences of 4,096 tokens with a 128,000-token vocabulary require about 2.10 GB just for two-byte scores. I consider fused linear cross-entropy or chunked loss computation and verify gradient agreement on small inputs.

## 10. Pretraining and post-training

Master syllabus domains 2,9

### 10.1 What does pretraining teach an LLM?

*Conceptual · Beginner · High*

A causal model learns to predict the next token across large text collections. That pressure teaches patterns in syntax, facts and code. The weights represent statistical regularities, so I still use current sources for changing business information.

### 10.2 How is next-token loss computed across a sequence?

*Technical · Intermediate · High*

Each position predicts the following token. I take the negative log probability of the correct token and average over valid targets. A causal mask prevents future access. Padding is excluded and I verify whether the library already shifts labels internally.

### 10.3 When would you use continued pretraining instead of instruction tuning?

*Comparison · Intermediate · High*

Continued pretraining exposes the model to domain language such as engineering manuals. Instruction tuning teaches it how to respond to tasks. For rapidly changing prices I would retrieve the price at request time because retraining introduces delay and stale facts.

### 10.4 How would you design a trustworthy pretraining data pipeline?

*Architecture · Advanced · High*

I record sources and usage rights, filter sensitive and low-quality material, remove near duplicates and reserve uncontaminated evaluation sets. I version the mixture and tokenizer. During training I checkpoint weights, optimizer, random state and data position for recovery.

### 10.5 Validation perplexity improves but customer satisfaction falls. Why?

*Scenario · Advanced · High*

Perplexity measures how predictable reference tokens are. It may reward common phrases while missing task completion, formatting or factual errors. I compare matched evaluation slices, human preferences and actual outcomes before deciding whether the new checkpoint is better.

### 10.6 Compute perplexity from correct-token log probabilities.

*Coding · Intermediate · High*

I average negative natural log probabilities across valid target tokens and exponentiate once. I compare runs only with compatible tokenization and identical evaluation text.

```python
from math import exp, log, isclose

def perplexity(log_probs):
    if not log_probs:
        raise ValueError("no scored tokens")
    return exp(-sum(log_probs) / len(log_probs))

assert isclose(perplexity([log(0.5), log(0.125)]), 4)
```

### 10.7 How would you allocate a limited training budget between more parameters and more tokens?

*Advanced · Expert · Medium*

I run smaller experiments across model sizes and token counts under comparable compute, then fit a rough trend using held-out loss and task scores. A larger undertrained model can waste serving memory. Data quality, repeat exposure and expected inference volume influence my final choice.

## 11. Instruction tuning

Master syllabus domains 2,9

### 11.1 What is instruction tuning intended to change?

*Conceptual · Beginner · High*

It teaches the model to respond to a request in a useful way. For example, the same article may be paired with instructions to summarize, extract names or classify tone. The instruction determines the task even when the source text stays the same.

### 11.2 How does a model learn which part of a conversation to answer?

*Technical · Intermediate · High*

A chat template serializes roles and boundaries using the expected control tokens. During supervised instruction tuning I can compute loss only on assistant responses. Earlier messages still affect predictions through attention even when their labels are ignored.

### 11.3 How does instruction tuning differ from few-shot prompting?

*Comparison · Intermediate · High*

Few-shot examples guide one request through its context. Instruction tuning changes weights or adapters across requests. I try examples first for a new format and consider tuning when repeated examples cost too many tokens or behavior remains inconsistent.

### 11.4 How would you construct a diverse instruction dataset?

*Architecture · Advanced · High*

I sample real task families with permission, remove sensitive fields and vary wording, lengths and formats. I include ambiguous requests and examples where clarification is appropriate. I hold out entire templates and customers to test generalization beyond memorized phrasing.

### 11.5 A tuned assistant refuses routine questions. What do you investigate?

*Scenario · Advanced · High*

I compare refusal rates on clearly allowed, ambiguous and restricted examples. I inspect class balance and repeated refusal wording in training data. I add carefully reviewed allowed examples near the decision boundary and confirm that unsafe acceptance has not increased.

### 11.6 Prepare a multi-turn assistant-only label mask.

*Coding · Intermediate · High*

I use role boundaries from an already tokenized chat template. The trainer sees all token IDs but ignored labels do not contribute directly to the loss. Real templates should preserve the correct assistant terminator.

```python
def assistant_labels(segments):
    ids, labels = [], []
    for role, tokens in segments:
        ids.extend(tokens)
        labels.extend(tokens if role == "assistant" else [-100]*len(tokens))
    if not any(x != -100 for x in labels):
        raise ValueError("no assistant targets")
    return ids, labels

assert assistant_labels([("user", [1,2]), ("assistant", [3,4])]) == (
    [1,2,3,4], [-100,-100,3,4])
```

### 11.7 How do you prove instruction tuning generalizes to unfamiliar wording?

*Advanced · Expert · High*

I hold out request templates, task combinations and data sources. I paraphrase the same intent and separately change one constraint at a time. I measure whether responses remain stable for paraphrases and change appropriately for new constraints. This exposes assistants that simply repeat a familiar format.

## 12. Supervised fine-tuning

Master syllabus domains 9

### 12.1 What is supervised fine-tuning and how is it related to instruction tuning?

*Conceptual · Beginner · High*

SFT updates a pretrained model using labeled examples of desired outputs. Instruction tuning describes the goal of following requests and often uses SFT. Training a model on paired noisy and corrected text is also SFT even without conversational instructions.

### 12.2 Why mask prompt tokens during response-only tuning?

*Technical · Intermediate · High*

I want the loss to reward the desired reply. I give prompt and padding positions an ignored label, commonly minus 100 in PyTorch. The model still reads the prompt. I decode the unmasked labels to verify that the response and end marker survived truncation.

### 12.3 Compare full fine-tuning, LoRA and QLoRA.

*Comparison · Intermediate · High*

Full tuning updates all weights. LoRA freezes the base and learns a low-rank update through two smaller matrices. QLoRA also loads a quantized base, commonly four-bit. It saves memory but adds quantization and runtime compatibility considerations.

### 12.4 How would you release adapters for several customers?

*Architecture · Advanced · High*

I pin each adapter to a base revision, tokenizer and chat template. The service resolves adapter IDs from authenticated tenant configuration. I test isolation in mixed batches, monitor load latency and keep the previous adapter ready for rollback.

### 12.5 Training loss falls but the tuned model copies examples. How do you respond?

*Scenario · Advanced · High*

I check near duplicates, split leakage and whether one response template dominates. I compare held-out generations with the base model across epochs. I reduce training duration or learning rate and increase example diversity before increasing adapter capacity.

### 12.6 Calculate trainable parameters for a LoRA update.

*Coding · Intermediate · High*

A rank-r update replaces a full trainable matrix with two factors. I count input times rank plus rank times output. This excludes bias and optimizer state and assumes a frozen base.

```python
def lora_count(d_in, d_out, rank):
    if not 0 < rank <= min(d_in, d_out):
        raise ValueError("invalid rank")
    return rank * (d_in + d_out)

assert lora_count(4096, 4096, 8) == 65536
```

### 12.7 Why might gradient accumulation differ from a single large batch in token-level SFT?

*Advanced · Expert · High*

If each microbatch loss is averaged independently, a short response can receive as much total weight as a long one. For a token-weighted objective I sum valid target losses and divide by the total valid tokens across the effective batch. I check distributed averaging and compare gradients with dropout disabled.

## 13. RLHF, DPO and PPO

Master syllabus domains 9

### 13.1 How does a classic RLHF pipeline work?

*Conceptual · Beginner · High*

I start with a supervised assistant, collect human rankings of candidate replies and train a reward model to prefer the selected reply. I then optimize the assistant against that reward, usually penalizing excessive movement from a reference model. Human review remains important.

### 13.2 What does PPO clip, and why?

*Technical · Intermediate · High*

PPO compares the new policy probability of a sampled action with its rollout-policy probability. It limits the incentive for large changes in the favorable direction using a clipped objective weighted by advantage. This is separate from a reference-model penalty and does not guarantee a hard distance limit.

### 13.3 How does DPO differ from reward-model-based PPO?

*Comparison · Intermediate · High*

DPO uses chosen and rejected answers directly. It encourages a larger preference margin relative to a reference model through a logistic loss. Standard offline DPO avoids a separate reward model and online rollouts. PPO offers more flexibility when reward depends on live environment outcomes.

### 13.4 How would you design a preference-labeling system?

*Architecture · Advanced · High*

I randomize response order, hide provider identities and give reviewers a rubric for correctness, usefulness and safety. I allow ties, double-label a subset and adjudicate disagreement. I separate prompts across splits so repeated requests cannot inflate evaluation scores.

### 13.5 Reward rises while answers become longer and less useful. What went wrong?

*Scenario · Advanced · High*

The reward model may have learned that length predicts approval. I compare similar-length answers under blinded review and track usefulness by response length. I add concise winning examples, reevaluate the reward model and roll back if independent quality falls.

### 13.6 Implement the standard DPO loss for one pair.

*Coding · Advanced · High*

I subtract the reference preference margin from the policy margin and apply negative log sigmoid after scaling. Inputs are summed response log probabilities under the same prompt. A stronger relative preference lowers this loss.

```python
from math import exp, log1p, log, isclose

def dpo(chosen, rejected, ref_chosen, ref_rejected, beta=0.1):
    z = beta * ((chosen - rejected) - (ref_chosen - ref_rejected))
    return max(0, -z) + log1p(exp(-abs(z)))

assert isclose(dpo(-2, -3, -2, -3), log(2))
assert dpo(-1, -5, -2, -3) < log(2)
```

### 13.7 How does the sign of advantage change PPO clipping?

*Advanced · Expert · Medium*

With a positive advantage and a clip range of 0.8 to 1.2, a probability ratio of 1.5 gets credit only up to 1.2 in the clipped surrogate. With a negative advantage, reducing the ratio below 0.8 gives no further benefit. The minimum of the two objectives keeps unfavorable moves visible.

## 14. Logits and softmax

Master syllabus domains 2,3

### 14.1 What is a logit?

*Conceptual · Beginner · Critical*

A logit is an unnormalized score. A model can give one token a score of four and another a score of two. The difference affects their relative odds. Neither score by itself tells me how likely a factual claim is to be true.

### 14.2 Why subtract the largest logit before applying softmax?

*Technical · Intermediate · Critical*

Softmax divides each exponential by the sum of all exponentials. Subtracting the same maximum from every logit cancels in that ratio and prevents positive exponential overflow. I check for a valid candidate first because all-masked scores need explicit handling.

### 14.3 When would you use sigmoid instead of softmax?

*Comparison · Intermediate · Critical*

Softmax distributes probability across mutually exclusive options, such as one next token. Independent sigmoids allow several labels to be true, such as urgent and billing. I tune decision thresholds per label when error costs differ.

### 14.4 How would you score candidate completions without generating them?

*Architecture · Advanced · Critical*

If the runtime supplies token scores, I condition on the same prompt and sum each candidate’s token log probabilities under teacher forcing. I include termination consistently. Longer strings usually accumulate more negative scores, so I choose a length policy based on the task.

### 14.5 A token has 99% probability but the answer is false. Why?

*Scenario · Advanced · Critical*

The probability describes a continuation given the prefix. A familiar false statement can be very predictable. I test calibration against labeled outcomes, verify factual fields against evidence and avoid displaying next-token probability as a truth score.

### 14.6 Write numerically stable softmax.

*Coding · Intermediate · Critical*

I subtract the largest score before exponentiating. Negative infinity is allowed for excluded tokens. I reject NaN, positive infinity and inputs with no finite candidate.

```python
from math import exp, isfinite, isclose

def softmax(scores):
    if not scores or any(not isfinite(x) and x != -float("inf")
                         for x in scores) or not isfinite(max(scores)):
        raise ValueError("invalid scores")
    peak = max(scores)
    weights = [exp(x - peak) for x in scores]
    total = sum(weights)
    return [x / total for x in weights]

assert softmax([1000, 1000]) == [0.5, 0.5]
assert isclose(sum(softmax([2, 1, -float("inf")])), 1)
```

### 14.7 What is the log-odds difference between two tokens after softmax?

*Advanced · Expert · High*

The log of their probability ratio equals the difference between their logits. A difference of two gives odds of about 7.39 to one at temperature one. Other candidates change their individual probabilities but cancel in this ratio. Filtering either token out breaks that comparison.

## 15. Temperature, top-k and top-p

Master syllabus domains 2

### 15.1 What does temperature change?

*Conceptual · Beginner · Critical*

For positive temperature I divide logits by it before softmax. Lower values concentrate probability on stronger tokens and higher values flatten the distribution. At zero I use a separate greedy path where supported. Division by zero is undefined.

### 15.2 How does nucleus sampling choose candidates?

*Technical · Intermediate · Critical*

I sort tokens by decreasing probability and keep the smallest prefix whose cumulative probability reaches p. I include the token that crosses the threshold, renormalize and sample. With probabilities 0.6, 0.3 and 0.1, a threshold of 0.8 keeps two tokens.

### 15.3 How do top-k and top-p behave on flat versus peaked distributions?

*Comparison · Intermediate · Critical*

Top-k keeps a fixed number of candidates. Top-p may keep one token when the model is confident and many when probabilities are spread out. I check the runtime’s filtering order because combining them can narrow the candidate set more than expected.

### 15.4 How would you design decoding profiles for different products?

*Architecture · Advanced · Critical*

For extraction I favor constrained output and a low-variance decoding path. For brainstorming I sample more broadly and deduplicate ideas. I store supported settings per model, evaluate repeated runs and record the profile with each release.

### 15.5 Temperature is zero but identical requests produce different answers. What do you check?

*Scenario · Advanced · Critical*

I compare the full rendered prompt, retrieved context, model revision and tools first. Near-tied logits can also change order with numerical or batching differences. I use deterministic fixtures for application logic and tolerance-based checks for live generation.

### 15.6 Implement temperature, top-k and nucleus sampling.

*Coding · Advanced · Critical*

I sort finite logits, keep the top k, apply temperature and normalize within that set. I retain the crossing token and use weighted sampling. This order is explicit so another implementation can reproduce my choices.

```python
from math import exp, isfinite
from random import Random

def sample(logits, temp, k, p, rng):
    if not logits or not 0 < p <= 1 or k < 1 or temp < 0:
        raise ValueError("invalid settings")
    if not all(map(isfinite, logits)) or not isfinite(temp):
        raise ValueError("finite values required")
    ids = sorted(range(len(logits)), key=logits.__getitem__, reverse=True)[:k]
    if temp == 0:
        return ids[0]
    weights = [exp((logits[i]-logits[ids[0]])/temp) for i in ids]
    target, running = p*sum(weights), 0
    for n, w in enumerate(weights, 1):
        running += w
        if running >= target:
            break
    return rng.choices(ids[:n], weights[:n])[0]

assert sample([0, 2], 0, 2, 1, Random(1)) == 1
assert sample([1, 2, 3], 1, 3, 0.5, Random(2)) == 2
```

### 15.7 Can temperature change a top-k set or a top-p set?

*Advanced · Expert · High*

Positive temperature preserves score order, so a fixed top-k set stays the same apart from tie handling and numerical effects. It changes probability concentration, so top-p can admit a different number of tokens. That is why I log filter order and inspect the retained mass during tuning.

## 16. Context windows and token management

Master syllabus domains 4

### 16.1 What does a context window include?

*Conceptual · Beginner · Critical*

It bounds how much tokenized material a model can process together. Instructions, history, documents, tool schemas and generated output can compete for space. I check separate input, output and reasoning limits for the selected endpoint before budgeting.

### 16.2 How would you budget a 32,000-token shared window?

*Technical · Intermediate · Critical*

If I reserve 4,000 for output, 2,000 for fixed instructions and tools, 6,000 for history and 1,000 for overhead, I have 19,000 for evidence. I count the serialized request again because separators and tool results also consume tokens.

### 16.3 When would you use long context, retrieval or summarization?

*Comparison · Intermediate · Critical*

I use long context when interactions across a whole document matter, retrieval when only a few passages are relevant and summaries for older conversation turns. Summaries lose details, so I retain source references and exact constraints separately.

### 16.4 How would you implement memory for a long-running assistant?

*Architecture · Advanced · Critical*

I store recent turns, verified user preferences and task state separately. A context builder retrieves only authorized relevant records and reserves output space. I support deletion and expiration, and keep source links so a generated summary can be corrected.

### 16.5 An answer is present in the prompt but the model ignores it. How do you isolate the problem?

*Scenario · Advanced · Critical*

I inspect the transmitted payload for truncation, then move the same evidence between the start, middle and end while holding other text fixed. If accuracy depends on placement, I remove distractions, rerank passages and measure the effect on grounded answers.

### 16.6 Pack ranked passages within a token budget.

*Coding · Intermediate · Critical*

I reserve fixed and output tokens first, then skip passages that do not fit. Counts include separators. This greedy approach favors rank and may miss a better combination of short passages.

```python
def pack(window, fixed, output, passages):
    left = window - fixed - output
    if min(window, fixed, output, left) < 0:
        raise ValueError("budget exceeded")
    selected = []
    for name, size in passages:
        if size < 0:
            raise ValueError("negative size")
        if size <= left:
            selected.append(name)
            left -= size
    return selected

assert pack(10, 3, 2, [('a', 4), ('b', 3), ('c', 1)]) == ['a','c']
try:
    pack(8, 6, 3, [])
except ValueError:
    pass
else:
    raise AssertionError("overflow accepted")
```

### 16.7 How would you manage a tool result larger than the remaining context?

*Advanced · Expert · High*

I store the authorized result outside the prompt, return a short summary and offer a scoped cursor for more pages. I reserve room for the next tool call and final response. For calculations I run the aggregation over all records server-side so truncation cannot change the total.

## 17. LLM inference and generation

Master syllabus domains 2,15

### 17.1 What is the difference between prefill and decode?

*Conceptual · Beginner · Critical*

Prefill processes prompt positions together and builds cached keys and values. Decode usually produces one new token per sequence per step using that cache. Long prompts often increase time to first token, while long answers increase total generation time.

### 17.2 How do you estimate KV cache memory?

*Technical · Intermediate · Critical*

For a conventional decoder I multiply two for keys and values by layers, stored tokens, KV heads, head width and bytes per element. With 32 layers, 4,096 tokens, eight KV heads, width 128 and two-byte values, that is 512 MiB for one sequence before overhead.

### 17.3 Compare greedy decoding, beam search and speculative decoding.

*Comparison · Intermediate · Critical*

Greedy decoding takes the highest score each step. Beam search keeps several promising prefixes and can help constrained translation. Speculative decoding proposes tokens with a cheaper model and verifies them with the target. Correct acceptance and correction can preserve the target distribution.

### 17.4 How would you serve many requests with different output lengths?

*Architecture · Advanced · Critical*

Continuous batching lets finished requests leave and new requests join between steps. Paged KV storage allocates cache in blocks. I set admission limits by token demand and monitor queue time, first-token delay and per-token latency to prevent long jobs starving short ones.

### 17.5 Time to first token doubles but output speed is unchanged. Where do you look?

*Scenario · Advanced · Critical*

I separate network, retrieval, queue and prefill spans. I compare prompt lengths, prefix-cache hit rate and batch sizes against the prior release. If long prompts dominate, I test shorter evidence or chunked prefill and verify that answer quality holds.

### 17.6 Estimate KV cache bytes across active sequences.

*Coding · Intermediate · Critical*

I sum actual stored lengths and multiply by the per-token key and value footprint. This assumes a standard full cache with identical layers and no sharing, compression or block rounding.

```python
def kv_bytes(lengths, layers, kv_heads, width, element_bytes):
    return sum(lengths) * 2 * layers * kv_heads * width * element_bytes

assert kv_bytes([4096], 32, 8, 128, 2) == 512 * 1024**2
```

### 17.7 Why might speculative decoding increase latency?

*Advanced · Expert · High*

A draft model adds work. If the target rejects proposals early, little useful progress comes from each verification pass. I measure accepted tokens per pass, draft overhead and end-to-end latency by workload. Highly batched servers may already use the hardware efficiently, leaving little benefit.

## 18. Model selection and routing

Master syllabus domains 2,16

### 18.1 How do you select an LLM for an enterprise task?

*Conceptual · Beginner · Critical*

I start with required language, modality, privacy, latency and output capabilities. I benchmark eligible models on representative cases. I compare cost per accepted result, including retries and human review, because cheap responses can create expensive corrections.

### 18.2 How would you train and calibrate a routing model?

*Technical · Intermediate · Critical*

I run candidate models on labeled requests and identify where the smaller one meets the quality bar. I train a classifier on features available before generation. I calibrate its scores on held-out traffic and set escalation thresholds using the cost of mistakes.

### 18.3 When would you use a cascade instead of routing before inference?

*Comparison · Intermediate · Critical*

A cascade starts cheaply and escalates after validation fails. It works when failure is easy to detect, like invalid structured fields. A direct router avoids paying twice for consistently difficult tasks. I compare tail latency as well as average spend.

### 18.4 Design a gateway for OpenAI, Anthropic Claude and Google Gemini.

*Architecture · Advanced · Critical*

I define a common request with typed content and a capability registry per model. Provider adapters translate roles, schemas, tool events and usage. I keep native extensions explicit, filter by policy before routing and test fallback behavior with recorded sanitized fixtures.

### 18.5 The cheapest route has a higher success rate but customers complain. What might be hidden?

*Scenario · Advanced · Critical*

Aggregates may be dominated by easy cases. I slice by language, complexity, customer tier and severity. I compare repeat requests, escalation and latency on matched traffic. I would restore the previous route for affected groups while testing a revised rule.

### 18.6 Route to the cheapest eligible model.

*Coding · Intermediate · Critical*

I filter on required capabilities and a measured quality floor before minimizing estimated cost. With no eligible route I fail explicitly. I would enforce residency and provider permissions before this function.

```python
def route(models, required, floor):
    valid = [m for m in models if required <= m["features"]
             and m["quality"] >= floor]
    if not valid:
        raise LookupError("no eligible route")
    return min(valid, key=lambda m: m["cost"])["id"]

models = [dict(id='a', features={'text'}, quality=.95, cost=1),
          dict(id='b', features={'text','image'}, quality=.92, cost=3)]
assert route(models, {'image'}, .90) == 'b'
```

### 18.7 A small call costs $0.01 and escalation adds $0.05. When is a cascade cheaper than a $0.05 direct call?

*Advanced · Expert · High*

Expected cost is $0.01 plus the escalation rate times $0.05. It is cheaper below 80% escalation and equal at 80%. This ignores validation cost and latency. I also measure undetected errors because a cheap cascade can silently accept poor results.

## 19. Multimodal LLMs

Master syllabus domains 2,17

### 19.1 How can a language model understand an image?

*Conceptual · Beginner · High*

One common design splits an image into patches and encodes them as vectors. A projector maps visual features into the language model’s representation space, or cross-attention connects the modalities. The decoder uses those features alongside the text when predicting tokens.

### 19.2 How are visual and language representations aligned?

*Technical · Intermediate · High*

A contrastive objective can pull matching captions and images together while separating mismatches. Generative training then teaches the decoder to answer using visual features. I test with swapped images because fluent answers may come from text priors alone.

### 19.3 When would you choose OCR plus text processing over a vision-language model?

*Comparison · Intermediate · High*

OCR gives inspectable text and coordinates for clean forms. A vision-language model may handle spatial layout, charts and damaged scans better. I compare field accuracy and cost on real layouts and combine both paths when disagreement is a useful review signal.

### 19.4 Design a multimodal invoice extraction service.

*Architecture · Advanced · High*

I validate files, normalize orientation and keep page IDs. I send relevant pages to an approved vision model, request typed fields with evidence regions and verify totals using decimal arithmetic. I route ambiguous amounts to review and restrict access to originals.

### 19.5 A model reads a chart correctly but reports the wrong value. How do you debug it?

*Scenario · Advanced · High*

I check axis units, logarithmic scales, legend colors, image resolution and cropping. I compare a chart-only crop with the full page and request the underlying series where available. I verify numeric claims against source data before publishing them.

### 19.6 Convert normalized evidence coordinates to an image crop.

*Coding · Intermediate · High*

I validate the box before mapping it to pixel edges. I round outward so boundary text survives. The page must have the same rotation and crop as the image used by the model.

```python
from math import floor, ceil

def crop_box(box, width, height):
    x, y, x2, y2 = box
    if not (0 <= x < x2 <= 1 and 0 <= y < y2 <= 1
            and width > 0 and height > 0):
        raise ValueError("invalid box")
    return floor(x*width), floor(y*height), ceil(x2*width), ceil(y2*height)

assert crop_box((.1, .2, .5, .8), 200, 100) == (20, 20, 100, 80)
```

### 19.7 How would you test whether a multimodal assistant really uses the image?

*Advanced · Expert · High*

I create paired images where one critical detail changes while the prompt stays fixed. I add text-only and blank-image controls. I measure whether the answer changes correctly and whether the model abstains when evidence disappears. I remove informative filenames and metadata to prevent shortcuts.

## 20. Image, audio and video generation

Master syllabus domains 2,15

### 20.1 How does a diffusion image generator work?

*Conceptual · Beginner · High*

Training teaches a network to predict noise or a related target at different corruption levels. Generation starts from noise and repeatedly updates the sample under prompt conditioning. Latent diffusion performs much of this work in a compressed space and decodes the result into pixels.

### 20.2 How does neural text-to-speech produce audio?

*Technical · Intermediate · High*

A typical pipeline normalizes text, predicts pronunciation and timing, then generates acoustic features or audio tokens. A vocoder or codec decoder produces the waveform. I evaluate pronunciation, intelligibility, speaker consistency and the delay before playback starts.

### 20.3 How do video generation and independent image generation differ?

*Comparison · Intermediate · High*

Video requires consistency in identity, motion and geometry across time. Models can use temporal attention or spatiotemporal latent patches to connect frames. Longer clips increase memory and compute, so I compare shorter segments with continuity checks against one long generation.

### 20.4 How would you expose media generation as a production API?

*Architecture · Advanced · High*

I validate inputs and usage permissions, create an idempotent job and return a job ID. Workers handle generation, safety checks and storage. Clients poll or receive verified callbacks. I cap duration and resolution, expire download links and support cancellation.

### 20.5 A generated training video drifts out of sync with narration. What do you check?

*Scenario · Advanced · High*

I compare audio sample rates, frame timestamps and actual segment durations. Constant offset suggests a start-time problem. Growing drift suggests mismatched clocks or frame-rate conversion. I align segments to a shared timeline and verify synchronization after final encoding.

### 20.6 Calculate audio sample boundaries for a fractional video frame rate.

*Coding · Intermediate · High*

I convert each absolute frame boundary to a sample position with rational arithmetic. Rounding one constant samples-per-frame value and accumulating it would cause drift.

```python
from fractions import Fraction

def sample_boundary(frame, rate=48000, fps=Fraction(30000, 1001)):
    return round(Fraction(frame * rate, 1) / fps)

assert sample_boundary(30000) == 48000 * 1001
assert sample_boundary(1) == 1602
```

### 20.7 Why can a higher diffusion guidance setting reduce output quality?

*Advanced · Expert · Medium*

Classifier-free guidance amplifies the difference between conditioned and unconditioned predictions. Stronger guidance can improve prompt adherence but also exaggerate colors or reduce diversity. I compare fixed seeds across several strengths and evaluate adherence, visual defects and variation separately.

## 21. Open-source, open-weight and proprietary models

Master syllabus domains 2,15

### 21.1 What is the difference between open weights and open source?

*Conceptual · Beginner · High*

Open weights means trained parameters are available under stated terms. Training data, code and redistribution rights may still be limited. For a Meta Llama deployment I check the exact release license and use policy before assuming I can distribute a modified model.

### 21.2 How would you reproduce a Qwen or Llama deployment across environments?

*Technical · Intermediate · High*

I pin the checkpoint revision, tokenizer, chat template, inference engine, precision and stop tokens. I compare rendered token IDs and selected logits on fixed examples. A wrong end-of-turn marker can break tool calls even when the weights are identical.

### 21.3 How would you compare Mistral, DeepSeek, Qwen and Llama with hosted alternatives?

*Comparison · Intermediate · High*

I select specific checkpoints or endpoints and evaluate matched tasks with their native templates. I measure coding correctness, multilingual quality, tool reliability and serving cost. I record license and hosting separately because a family name alone cannot establish either.

### 21.4 When does self-hosting become economically attractive?

*Architecture · Advanced · High*

I compare monthly GPU, redundancy, staffing and support costs against actual hosted token charges. A steady high-volume workload may use dedicated GPUs efficiently. Bursty demand can leave them idle. I include peak capacity, upgrades and incident response in the break-even estimate.

### 21.5 A quantized local replacement loses quality. How do you distinguish causes?

*Scenario · Advanced · High*

I compare the hosted baseline, a high-precision local checkpoint and its quantized version using equivalent prompts. I verify templates and decoding first. If only quantization loses quality, I test a higher precision or retain sensitive layers at greater precision.

### 21.6 Estimate monthly hosted versus self-managed inference costs.

*Coding · Intermediate · High*

I charge input and output separately per million tokens and compare with the full replica cost plus operations. The example uses fictional rates and assumes both options meet the same service objectives.

```python
from decimal import Decimal as D

def costs(input_m, output_m, in_rate, out_rate, replicas, hourly, ops):
    return (input_m*in_rate + output_m*out_rate,
            replicas*hourly*730 + ops)

assert costs(100, 20, D("2"), D("8"), 2, D("1.5"), 500) == (360, 2690)
```

### 21.7 What hidden costs can reverse a self-hosting break-even estimate?

*Advanced · Expert · High*

I include idle failover replicas, regional duplication, cache memory, model downloads, patching, observability and staff time. I rerun the estimate at low, typical and peak utilization using measured throughput. If profitability requires near-perfect utilization, I consider a smaller reserved pool with an approved overflow route.

## 22. LLM API integration

Master syllabus domains 11,12

### 22.1 What belongs in a production LLM API client?

*Conceptual · Beginner · Critical*

I keep authentication, timeouts, request serialization, error handling and usage accounting in one adapter. I return typed content, completion status and request IDs. Credentials come from managed configuration and logs exclude sensitive prompts by default.

### 22.2 How do OpenAI Responses, Claude Messages and Gemini generateContent differ in Python?

*Technical · Intermediate · Critical*

OpenAI Responses accepts input and exposes an output_text convenience property. Claude Messages returns typed content blocks and takes an output limit. Gemini accepts contents and returns candidates with parts. I inspect native statuses and non-text items before treating any response as a completed answer.

### 22.3 When would you use Cohere Chat, Mistral Conversations or Amazon Bedrock Converse?

*Comparison · Intermediate · Critical*

I would test Cohere Chat for document-based responses, Mistral Conversations for provider-managed interaction state and Bedrock Converse for a shared AWS interface across supported models. I verify retention, supported features and region availability on the selected deployment.

### 22.4 How would you preserve conversation state across providers including DeepSeek?

*Architecture · Advanced · Critical*

I store ordered typed turns with tool call IDs and results in the application. For a stateless chat endpoint I resend the relevant history. I translate roles per adapter, respect provider-specific state requirements and avoid forwarding private metadata into another provider.

### 22.5 An API starts returning 429s and intermittent timeouts. What is your recovery plan?

*Scenario · Advanced · Critical*

I distinguish exhausted quota from temporary throttling, honor retry hints and use bounded exponential backoff with jitter inside a total deadline. I limit concurrent tokens, coordinate SDK retries and avoid replaying tools after partial success. I alert on sustained saturation.

### 22.6 Write provider-specific Python calls behind one text interface.

*Coding · Advanced · Critical*

I inject initialized clients and approved model IDs. These minimal calls demonstrate request translation for OpenAI, Anthropic and Google. The test uses local fakes. Before deployment I would inspect finish reasons, refusals and non-text blocks in each native response.

```python
from types import SimpleNamespace as NS

def ask(provider, client, model, prompt):
    if provider == "openai":
        return client.responses.create(model=model, input=prompt).output_text
    if provider == "claude":
        msg = client.messages.create(model=model, max_tokens=512,
              messages=[{"role": "user", "content": prompt}])
        return "".join(b.text for b in msg.content if b.type == "text")
    if provider == "gemini":
        return client.models.generate_content(model=model, contents=prompt).text
    raise ValueError("unknown provider")

fake = NS(responses=NS(create=lambda model, input: NS(output_text=input)),
          messages=NS(create=lambda model, max_tokens, messages:
              NS(content=[NS(type="text", text=messages[0]["content"])])),
          models=NS(generate_content=lambda model, contents: NS(text=contents)))
for provider in ("openai", "claude", "gemini"):
    assert ask(provider, fake, "demo", "hello") == "hello"
```

### 22.7 How would you test an OpenAI-compatible endpoint before moving a tool-using application to it?

*Advanced · Expert · High*

I replay sanitized fixtures for parallel calls, empty text, interrupted streams, Unicode arguments, usage fields and stop reasons. I compare application outcomes and event sequencing. A compatible request shape alone does not guarantee the same schema enforcement, retry behavior or conversation state.

## 23. Structured output and JSON generation

Master syllabus domains 4,11

### 23.1 How does valid JSON differ from a valid business record?

*Conceptual · Beginner · Critical*

JSON syntax only means a parser can read the text. A schema can require an integer amount and currency. Business validation must still check that the amount matches the invoice and the currency is allowed for the account.

### 23.2 How does constrained decoding enforce a schema?

*Technical · Intermediate · Critical*

A runtime can track the current grammar state and mask tokens that cannot continue a valid output. The available token set changes as fields are filled. This can improve structural reliability, but it cannot decide whether a plausible order number belongs to the user.

### 23.3 Compare a prompt-only format, JSON mode and strict structured output.

*Comparison · Intermediate · Critical*

Prompt-only formatting is portable but fragile. JSON mode targets parseable JSON where supported. Strict structured output adds supported schema constraints. I check model-specific restrictions and still handle refusals, incomplete responses and unsupported schema keywords.

### 23.4 How would you evolve a structured response contract?

*Architecture · Advanced · Critical*

I version the schema and parser together, maintain examples for old and new consumers and deploy compatible readers before changing writers. I distinguish unknown fields from missing required values. I monitor validation failures by schema revision during rollout.

### 23.5 A streamed JSON response stops halfway through. What should the application do?

*Scenario · Advanced · Critical*

I keep fragments in a bounded buffer until the stream completes and check the finish reason. If the output limit was reached, I reduce scope or retry with a suitable limit. I never commit partially parsed records or silently invent missing fields.

### 23.6 Parse an exact JSON contract for a payment amount.

*Coding · Intermediate · Critical*

I reject duplicate keys, unexpected fields, booleans masquerading as integers and invalid amounts. The caller must still verify the amount against an authorized source before taking action.

```python
import json

def unique(pairs):
    if len(dict(pairs)) != len(pairs):
        raise ValueError("duplicate key")
    return dict(pairs)

def payment(raw):
    obj = json.loads(raw, object_pairs_hook=unique)
    if type(obj) is not dict or set(obj) != {"cents", "currency"}:
        raise ValueError("unexpected shape")
    if type(obj["cents"]) is not int or obj["cents"] <= 0 or obj["currency"] != "USD":
        raise ValueError("invalid payment")
    return obj

assert payment('{"cents":100,"currency":"USD"}')["cents"] == 100
for raw in ['{"cents":true,"currency":"USD"}','{"cents":1,"cents":2,"currency":"USD"}']:
    try:
        payment(raw)
    except ValueError:
        continue
    raise AssertionError("bad record accepted")
```

### 23.7 How do you represent missing, unknown and inapplicable values without inventing data?

*Advanced · Expert · High*

I define a status enum and a nullable value, then enforce their relationship in application code. A missing invoice date can mean unreadable, absent or irrelevant. Each status can trigger a different review path. I test that an unknown value never becomes zero or an empty date.

## 24. Function calling and tool calling

Master syllabus domains 4,7

### 24.1 Who executes a model-requested function?

*Conceptual · Beginner · Critical*

For an application-defined function, the model proposes a name and arguments. My application validates them, checks authorization, invokes the implementation and returns the result with the call ID. Provider-managed tools can execute remotely, so I document which system owns each action.

### 24.2 How do you handle streamed tool arguments?

*Technical · Intermediate · Critical*

I group deltas by call ID or stream index, assemble arguments in order and wait for the completion event. I parse and validate the finished object once. I reject unknown tools and enforce size limits before handing any request to an executor.

### 24.3 When would you use structured output instead of a tool call?

*Comparison · Intermediate · Critical*

I use structured output when I need data for the caller, such as a classified ticket. I use a tool call when the assistant needs an external operation or fact, such as checking stock. The final user response can still be structured after the lookup.

### 24.4 How would you execute multiple tools in one turn?

*Architecture · Advanced · Critical*

I identify independent reads and run them concurrently with separate timeouts. I serialize dependent operations and writes that share state. I associate each result with its original call, bound the number of rounds and require approval for consequential actions.

### 24.5 A refund tool times out after submitting a payment. How do you prevent a duplicate?

*Scenario · Advanced · Critical*

I persist an operation ID before submission and pass it as an idempotency key where supported. I reconcile status with the payment service before retrying. If the outcome is unknown and there is no safe status check, I pause for review.

### 24.6 Implement an authorized read-only tool dispatcher.

*Coding · Advanced · Critical*

I allow one known operation and check exact argument types. Tenant identity comes from trusted session state. I scope the lookup before returning a result so the model cannot select another customer’s records.

```python
def dispatch(name, args, tenant, records):
    if name != "status" or type(args) is not dict or set(args) != {"order"}:
        raise ValueError("unsupported call")
    order = args["order"]
    if type(order) is not str or not 1 <= len(order) <= 64:
        raise ValueError("invalid order")
    return records.get((tenant, order), "unavailable")

db = {("A", "42"): "shipped"}
assert dispatch("status", {"order":"42"}, "A", db) == "shipped"
assert dispatch("status", {"order":"42"}, "B", db) == "unavailable"
```

### 24.7 Can an idempotency table alone guarantee exactly one external side effect?

*Advanced · Expert · High*

No. A worker can crash after the external service commits but before the local table records success. I use a stable operation key at the external boundary, persist intent and reconcile ambiguous states. Without downstream deduplication or a reliable lookup, some cases require manual resolution.

## 25. Hallucinations and model limitations

Master syllabus domains 2,5,14

### 25.1 Why do fluent language models invent facts?

*Conceptual · Beginner · Critical*

The training objective rewards likely continuations. When evidence is missing, a plausible pattern can still receive a high score. I give the model an explicit way to report missing information and verify important claims against an authoritative source.

### 25.2 How do you separate retrieval failures from generation failures?

*Technical · Intermediate · Critical*

I label whether supporting evidence exists, was retrieved and survived context packing. I rerun generation with a verified passage. If that fixes the answer, I investigate retrieval and packing. If it still fails, I inspect interpretation, instructions and the model.

### 25.3 How do grounding, self-consistency and external verification differ?

*Comparison · Intermediate · Critical*

Grounding supplies evidence. Self-consistency compares repeated generations and can reduce unstable mistakes, but repeated answers may share the same error. External verification checks a claim against an independent source or computation. I use deterministic checks for totals and dates.

### 25.4 Design a customer policy assistant that can abstain.

*Architecture · Advanced · Critical*

I retrieve authorized policies by effective date and region, require source references for material claims and check that the cited passages support them. Missing or conflicting evidence triggers clarification or handoff. I track unsupported claims alongside unnecessary refusals.

### 25.5 A model cites real documents that contradict its answers. How do you measure and fix this?

*Scenario · Advanced · Critical*

I split answers into checkable claims and label each citation as supporting, contradicting or insufficient. I measure coverage as well as precision. I inspect whether the wrong version was retrieved, then test claim-level citation checks on independently reviewed cases.

### 25.6 Calculate support precision and coverage for single-citation claims.

*Coding · Intermediate · Critical*

I assume a reviewer has labeled each claim as supported, contradicted, insufficient or uncited. Precision measures support among cited claims. Coverage uses all claims. This code aggregates judgments and does not decide entailment.

```python
def grounding(labels):
    if not set(labels) <= {"supported", "contradicted", "insufficient", "uncited"}:
        raise ValueError("unknown label")
    good = labels.count("supported")
    cited = len(labels) - labels.count("uncited")
    return (good / cited if cited else None,
            good / len(labels) if labels else None)

assert grounding(["supported","contradicted","uncited"]) == (0.5, 1/3)
assert grounding(["uncited"]) == (None, 0)
```

### 25.7 How would you choose an abstention threshold for a factual assistant?

*Advanced · Expert · High*

I rank validation cases by an evidence-based confidence score and plot error among answered cases against the fraction answered. I choose a point that fits the error budget and review capacity, then validate on fresh traffic by cohort. I report coverage so refusing everything cannot appear successful.

## Primary references

- [OpenAI • Responses and text generation](https://developers.openai.com/api/docs/guides/text?lang=python)
- [Anthropic • Claude Messages](https://platform.claude.com/docs/en/api/python/messages/create)
- [Google • Gemini text generation](https://ai.google.dev/gemini-api/docs/text-generation)
- [Meta • Llama 3.1 example license](https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE)
- [Mistral • Conversations](https://docs.mistral.ai/inference/conversations)
- [DeepSeek • Multi-round chat](https://api-docs.deepseek.com/guides/multi_round_chat/)
- [Qwen • Tokenization and chat concepts](https://qwen.readthedocs.io/en/v3.0/getting_started/concepts.html)
- [Cohere • Chat v2](https://docs.cohere.com/v2/reference/chat)
- [AWS • Bedrock Converse](https://docs.aws.amazon.com/en_en/bedrock/latest/userguide/conversation-inference.html)
- [Transformer • Attention Is All You Need](https://arxiv.org/abs/1706.03762)
- [RLHF • Training language models to follow instructions](https://arxiv.org/abs/2203.02155)
- [DPO • Direct Preference Optimization](https://arxiv.org/abs/2305.18290)
- [Diffusion • Denoising Diffusion Probabilistic Models](https://arxiv.org/abs/2006.11239)
