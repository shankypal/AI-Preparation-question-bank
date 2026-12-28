"""25 offline LLM exercises. Run with Python 3.10+ and assertions enabled."""
if not __debug__:
    raise RuntimeError("Enable assertions for this exercise suite")


# 1. Compute precision and recall from confusion counts.
def scores(tp, fp, fn):
    if min(tp, fp, fn) < 0:
        raise ValueError("negative count")
    return (tp / (tp + fp) if tp + fp else None,
            tp / (tp + fn) if tp + fn else None)

assert scores(8, 2, 8) == (0.8, 0.5)
assert scores(0, 0, 0) == (None, None)


# 2. Implement one gradient step for a linear neuron.
def train_step(x, y, w, b, rate):
    error = w * x + b - y
    return w - rate * error * x, b - rate * error

assert train_step(2, 3, 1, 0, 0.5) == (2, 0.5)


# 3. Implement a pre-normalized residual sublayer for one token.
def residual(x, transform):
    mean = sum(x) / len(x)
    var = sum((v - mean)**2 for v in x) / len(x)
    y = transform([(v - mean) / (var + 1e-5)**0.5 for v in x])
    return [a + b for a, b in zip(x, y, strict=True)]

assert residual([3, 3], lambda z: z) == [3, 3]


# 4. Construct a decoder mask and a cross-attention mask.
def masks(target_len, source_valid):
    causal = [[j <= i for j in range(target_len)]
              for i in range(target_len)]
    cross = [list(source_valid) for _ in range(target_len)]
    return causal, cross

assert masks(2, [True, False]) == (
    [[True, False], [True, True]], [[True, False], [True, False]])


# 5. Compute one attention head for one query with a key mask.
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


# 6. Rotate a pair of coordinates as in RoPE.
from math import sin, cos, pi, isclose

def rotate(x, y, pos, freq):
    a = pos * freq
    return x*cos(a) - y*sin(a), x*sin(a) + y*cos(a)

x, y = rotate(1, 0, 1, pi/2)
assert isclose(x, 0, abs_tol=1e-9) and isclose(y, 1)


# 7. Implement one BPE training merge.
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


# 8. Implement cosine similarity with input checks.
from math import hypot, isclose

def cosine(a, b):
    denom = hypot(*a) * hypot(*b)
    if not denom:
        raise ValueError("zero vector")
    return sum(x*y for x, y in zip(a, b, strict=True)) / denom

assert isclose(cosine([1, 2], [2, 4]), 1)
assert cosine([1, 0], [0, 1]) == 0


# 9. Implement a bounded greedy generation loop.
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


# 10. Compute perplexity from correct-token log probabilities.
from math import exp, log, isclose

def perplexity(log_probs):
    if not log_probs:
        raise ValueError("no scored tokens")
    return exp(-sum(log_probs) / len(log_probs))

assert isclose(perplexity([log(0.5), log(0.125)]), 4)


# 11. Prepare a multi-turn assistant-only label mask.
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


# 12. Calculate trainable parameters for a LoRA update.
def lora_count(d_in, d_out, rank):
    if not 0 < rank <= min(d_in, d_out):
        raise ValueError("invalid rank")
    return rank * (d_in + d_out)

assert lora_count(4096, 4096, 8) == 65536


# 13. Implement the standard DPO loss for one pair.
from math import exp, log1p, log, isclose

def dpo(chosen, rejected, ref_chosen, ref_rejected, beta=0.1):
    z = beta * ((chosen - rejected) - (ref_chosen - ref_rejected))
    return max(0, -z) + log1p(exp(-abs(z)))

assert isclose(dpo(-2, -3, -2, -3), log(2))
assert dpo(-1, -5, -2, -3) < log(2)


# 14. Write numerically stable softmax.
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


# 15. Implement temperature, top-k and nucleus sampling.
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


# 16. Pack ranked passages within a token budget.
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


# 17. Estimate KV cache bytes across active sequences.
def kv_bytes(lengths, layers, kv_heads, width, element_bytes):
    return sum(lengths) * 2 * layers * kv_heads * width * element_bytes

assert kv_bytes([4096], 32, 8, 128, 2) == 512 * 1024**2


# 18. Route to the cheapest eligible model.
def route(models, required, floor):
    valid = [m for m in models if required <= m["features"]
             and m["quality"] >= floor]
    if not valid:
        raise LookupError("no eligible route")
    return min(valid, key=lambda m: m["cost"])["id"]

models = [dict(id='a', features={'text'}, quality=.95, cost=1),
          dict(id='b', features={'text','image'}, quality=.92, cost=3)]
assert route(models, {'image'}, .90) == 'b'


# 19. Convert normalized evidence coordinates to an image crop.
from math import floor, ceil

def crop_box(box, width, height):
    x, y, x2, y2 = box
    if not (0 <= x < x2 <= 1 and 0 <= y < y2 <= 1
            and width > 0 and height > 0):
        raise ValueError("invalid box")
    return floor(x*width), floor(y*height), ceil(x2*width), ceil(y2*height)

assert crop_box((.1, .2, .5, .8), 200, 100) == (20, 20, 100, 80)


# 20. Calculate audio sample boundaries for a fractional video frame rate.
from fractions import Fraction

def sample_boundary(frame, rate=48000, fps=Fraction(30000, 1001)):
    return round(Fraction(frame * rate, 1) / fps)

assert sample_boundary(30000) == 48000 * 1001
assert sample_boundary(1) == 1602


# 21. Estimate monthly hosted versus self-managed inference costs.
from decimal import Decimal as D

def costs(input_m, output_m, in_rate, out_rate, replicas, hourly, ops):
    return (input_m*in_rate + output_m*out_rate,
            replicas*hourly*730 + ops)

assert costs(100, 20, D("2"), D("8"), 2, D("1.5"), 500) == (360, 2690)


# 22. Write provider-specific Python calls behind one text interface.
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


# 23. Parse an exact JSON contract for a payment amount.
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


# 24. Implement an authorized read-only tool dispatcher.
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


# 25. Calculate support precision and coverage for single-citation claims.
def grounding(labels):
    if not set(labels) <= {"supported", "contradicted", "insufficient", "uncited"}:
        raise ValueError("unknown label")
    good = labels.count("supported")
    cited = len(labels) - labels.count("uncited")
    return (good / cited if cited else None,
            good / len(labels) if labels else None)

assert grounding(["supported","contradicted","uncited"]) == (0.5, 1/3)
assert grounding(["uncited"]) == (None, 0)

print("All 25 exercise sections passed.")
