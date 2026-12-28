# Python and AI backend engineering

64 coding problems across 32 topics for engineers with five years of experience. Choose a problem, state the contract and failure cases, then code before opening the solution. For a mock interview, allow 10 minutes for a warm-up, 25 for implementation and 10 for a production follow-up.

**Difficulty** · 7 beginner · 20 intermediate · 21 advanced · 16 expert

## Running the lab

Use Python 3.14 in an isolated environment. Run these commands from the extracted backend_lab folder. Activate the environment before installing dependencies.

```sh
python -m venv .venv
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
# On macOS or Linux use source .venv/bin/activate instead
python -m pip install -r requirements.txt
python p01.py
python check.py p01.py p02.py
python check.py
```

Each file contains its own sample input. Edit the fixture or add an assertion to try an edge case. The runner launches a fresh process per file and compares standard output with expected.json. A successful run ends with `Failures: []`. Installation requires package access. No API keys, Redis server or model downloads are needed for the exercises. The package list pins direct dependencies only.

The examples use local data, small numeric vectors, scripted decisions, in-process MCP and FastAPI tests, local Chroma, mock HTTP and simulated Redis responses. These checks cover sample behavior. A deployment also needs live integration, load, disconnect, recovery and permission tests.

## Topic index

1. [Python fundamentals](#topic-1)
2. [Object-oriented design](#topic-2)
3. [Data structures](#topic-3)
4. [Decorators](#topic-4)
5. [Generators](#topic-5)
6. [Iterators](#topic-6)
7. [Context managers](#topic-7)
8. [Exception handling](#topic-8)
9. [Type hints](#topic-9)
10. [AsyncIO](#topic-10)
11. [Multithreading](#topic-11)
12. [Multiprocessing](#topic-12)
13. [Pydantic](#topic-13)
14. [FastAPI](#topic-14)
15. [REST APIs](#topic-15)
16. [WebSockets](#topic-16)
17. [Streaming](#topic-17)
18. [LLM API integration](#topic-18)
19. [Embeddings](#topic-19)
20. [Vector database integration](#topic-20)
21. [RAG implementation](#topic-21)
22. [Agent implementation](#topic-22)
23. [Tool calling](#topic-23)
24. [MCP server implementation](#topic-24)
25. [Structured outputs](#topic-25)
26. [Prompt templates](#topic-26)
27. [Memory implementation](#topic-27)
28. [Evaluation](#topic-28)
29. [Testing and mocking](#topic-29)
30. [Database integration](#topic-30)
31. [Redis and queues](#topic-31)
32. [Authentication and authorization](#topic-32)

<a id="topic-1"></a>

## 1. Python fundamentals

### 1 · Beginner · [p01.py](backend_lab/p01.py)

**Problem statement**  
Count normalized nonempty labels while preserving first-seen order.

**Approach**  
Use a dictionary and Unicode case folding.

**Complete Python code**

```python
def counts(labels: list[str]) -> dict[str, int]:
    result = {}
    for label in labels:
        key = label.strip().casefold()
        if key:
            result[key] = result.get(key, 0) + 1
    return result

print(counts([" AI ", "ai", "", "RAG"]))
```

**Step-by-step explanation**

1. Strip whitespace
2. Fold case and ignore blanks
3. Increment the existing count

**Sample input**  
 AI , ai, blank, RAG

**Sample output**

```text
{'ai': 2, 'rag': 1}
```

**Time complexity**  
`O(c) expected for c characters`

**Space complexity**  
`O(c) for distinct strings`

**Error handling**  
Blank labels are skipped. Require strings at the API boundary.

**Production improvements**  
Define whether Unicode normalization is required for imported labels.

### 2 · Intermediate · [p02.py](backend_lab/p02.py)

**Problem statement**  
Split an integer token budget across weighted requests without losing a token.

**Approach**  
Allocate floors and distribute leftovers by largest remainder.

**Complete Python code**

```python
def allocate(total: int, weights: list[int]) -> list[int]:
    scale = sum(weights)
    if total < 0 or scale <= 0 or any(w < 0 for w in weights):
        raise ValueError("invalid budget")
    parts = [divmod(total*w, scale) for w in weights]
    out = [q for q, _ in parts]
    order = sorted(range(len(parts)), key=lambda i: -parts[i][1])
    for i in order[:total-sum(out)]:
        out[i] += 1
    return out

print(allocate(10, [1, 1, 2]))
```

**Step-by-step explanation**

1. Validate nonnegative weights
2. Use integer division to avoid floating error
3. Break equal remainders by original index

**Sample input**  
Budget 10, weights 1, 1, 2

**Sample output**

```text
[3, 2, 5]
```

**Time complexity**  
`O(n log n) for n requests`

**Space complexity**  
`O(n) for allocations and ranks`

**Error handling**  
Reject negative budgets or a zero total weight.

**Production improvements**  
Add minimum allocations and starvation protection across batches.

<a id="topic-2"></a>

## 2. Object-oriented design

### 3 · Beginner · [p03.py](backend_lab/p03.py)

**Problem statement**  
Model an immutable inference price and calculate a bill in integer micro-units.

**Approach**  
Use a frozen data class to keep rates and behavior together.

**Complete Python code**

```python
from dataclasses import dataclass

@dataclass(frozen=True, slots=True)
class Price:
    incoming: int
    outgoing: int

    def bill(self, inputs: int, outputs: int) -> int:
        if min(inputs, outputs, self.incoming, self.outgoing) < 0:
            raise ValueError("negative usage or rate")
        return inputs*self.incoming + outputs*self.outgoing

print(Price(2, 5).bill(10, 4))
```

**Step-by-step explanation**

1. Initialize the rate card
2. Check rates and usage
3. Multiply each count by its rate and add

**Sample input**  
Rates 2 and 5, usage 10 and 4

**Sample output**

```text
40
```

**Time complexity**  
`O(1) arithmetic for bounded integers`

**Space complexity**  
`O(1)`

**Error handling**  
Negative counts or rates raise ValueError.

**Production improvements**  
Version the rate card and separate cached inputs.

### 4 · Advanced · [p04.py](backend_lab/p04.py)

**Problem statement**  
Design a provider adapter that fails over only on temporary unavailability.

**Approach**  
Use composition and structural typing to isolate the retry decision.

**Complete Python code**

```python
from typing import Protocol

class Provider(Protocol):
    def generate(self, prompt: str) -> str: ...

class Offline:
    def generate(self, prompt: str) -> str:
        raise ConnectionError("offline")

class Echo:
    def generate(self, prompt: str) -> str:
        return prompt

def ask(providers: list[Provider], prompt: str) -> str:
    for provider in providers:
        try:
            return provider.generate(prompt)
        except ConnectionError:
            continue
    raise RuntimeError("no provider available")

print(ask([Offline(), Echo()], "hello"))
```

**Step-by-step explanation**

1. Define a provider contract
2. Try approved providers in order
3. Propagate permanent errors immediately

**Sample input**  
Offline provider followed by local echo of hello

**Sample output**

```text
hello
```

**Time complexity**  
`O(p) dispatches plus provider time`

**Space complexity**  
`O(1) auxiliary excluding result and provider list`

**Error handling**  
Only ConnectionError is retried. Exhaustion raises RuntimeError.

**Production improvements**  
Filter destinations by residency and use a shared deadline. Restrict to safe reads.

<a id="topic-3"></a>

## 3. Data structures

### 5 · Intermediate · [p05.py](backend_lab/p05.py)

**Problem statement**  
Implement a fixed-capacity LRU cache for computed values.

**Approach**  
Use OrderedDict for constant-time promotion and eviction.

**Complete Python code**

```python
from collections import OrderedDict

class LRU:
    def __init__(self, capacity: int):
        if capacity < 1:
            raise ValueError("capacity")
        self.capacity = capacity
        self.data: OrderedDict[str, int] = OrderedDict()

    def get(self, key: str) -> int:
        self.data.move_to_end(key)
        return self.data[key]

    def put(self, key: str, value: int):
        self.data[key] = value
        self.data.move_to_end(key)
        if len(self.data) > self.capacity:
            self.data.popitem(last=False)

cache = LRU(2)
cache.put("a", 1)
cache.put("b", 2)
cache.get("a")
cache.put("c", 3)
print(list(cache.data))
```

**Step-by-step explanation**

1. Insert or update a key
2. Move successful reads to the end
3. Evict the oldest key on overflow

**Sample input**  
Capacity two, insert a and b, read a, insert c

**Sample output**

```text
['a', 'c']
```

**Time complexity**  
`O(1) expected per operation`

**Space complexity**  
`O(k) entries for capacity k`

**Error handling**  
Missing keys raise KeyError and invalid capacity fails early.

**Production improvements**  
Add synchronization, expiry and permission-aware keys.

### 6 · Expert · [p06.py](backend_lab/p06.py)

**Problem statement**  
Order an agent task graph and reject cycles or missing prerequisites.

**Approach**  
Use a topological sorter with explicit validation of external references.

**Complete Python code**

```python
from graphlib import TopologicalSorter

def schedule(graph: dict[str, list[str]]) -> list[str]:
    unknown = {x for deps in graph.values() for x in deps} - graph.keys()
    if unknown:
        raise ValueError(sorted(unknown))
    return list(TopologicalSorter(graph).static_order())

print(schedule({"fetch": [], "extract": ["fetch"], "verify": ["extract"]}))
```

**Step-by-step explanation**

1. Collect declared nodes
2. Reject undeclared parents
3. Release ready nodes until the graph is exhausted

**Sample input**  
fetch, extract after fetch, verify after extract

**Sample output**

```text
['fetch', 'extract', 'verify']
```

**Time complexity**  
`O(V + E) vertices and edges`

**Space complexity**  
`O(V + E)`

**Error handling**  
Missing parents raise ValueError. Cycles raise graphlib.CycleError.

**Production improvements**  
Persist completed node IDs and fence duplicate dispatches.

<a id="topic-4"></a>

## 4. Decorators

### 7 · Intermediate · [p07.py](backend_lab/p07.py)

**Problem statement**  
Write a signature-preserving decorator that records failed and successful calls.

**Approach**  
Use ParamSpec and wraps so annotations and metadata remain useful.

**Complete Python code**

```python
from collections import Counter
from collections.abc import Callable
from functools import wraps
from typing import ParamSpec, TypeVar

P = ParamSpec("P")
R = TypeVar("R")
attempts = Counter()

def counted(fn: Callable[P, R]) -> Callable[P, R]:
    @wraps(fn)
    def inner(*args: P.args, **kwargs: P.kwargs) -> R:
        attempts[fn.__qualname__] += 1
        return fn(*args, **kwargs)
    return inner

@counted
def twice(n: int) -> int:
    return n*2

twice(3)
print(twice(4), attempts["twice"])
```

**Step-by-step explanation**

1. Capture the callable
2. Increment the attempt count before dispatch
3. Return its value or propagate the exception

**Sample input**  
Two calls to twice with 3 and 4

**Sample output**

```text
8 2
```

**Time complexity**  
`O(1) expected overhead per call`

**Space complexity**  
`O(f) for f distinct functions`

**Error handling**  
Exceptions propagate and still count as attempts.

**Production improvements**  
Use bounded metric labels and synchronize updates in concurrent workers.

### 8 · Advanced · [p08.py](backend_lab/p08.py)

**Problem statement**  
Decorate an idempotent read with bounded exponential backoff.

**Approach**  
Inject a sleeper to test retries without waiting.

**Complete Python code**

```python
from functools import wraps

def retry(attempts, sleep):
    if attempts < 1:
        raise ValueError("attempts")
    def decorate(fn):
        @wraps(fn)
        def call(*args, **kwargs):
            for i in range(attempts):
                try:
                    return fn(*args, **kwargs)
                except TimeoutError:
                    if i+1 == attempts:
                        raise
                    sleep(2**i)
        return call
    return decorate

delays = []
answers = iter([None, None, "ok"])

@retry(3, delays.append)
def read():
    value = next(answers)
    if value is None:
        raise TimeoutError
    return value

print(read(), delays)
```

**Step-by-step explanation**

1. Validate the attempt budget
2. Catch only TimeoutError
3. Delay between failures and preserve the last exception

**Sample input**  
Two timeouts then ok, three attempts

**Sample output**

```text
ok [1, 2]
```

**Time complexity**  
`O(a) calls and O(2^a) uncapped delay for a attempts`

**Space complexity**  
`O(1) auxiliary`

**Error handling**  
Permanent errors bypass retries. The final timeout propagates.

**Production improvements**  
Cap backoff and add jitter and an absolute deadline.

<a id="topic-5"></a>

## 5. Generators

### 9 · Beginner · [p09.py](backend_lab/p09.py)

**Problem statement**  
Yield fixed-size document batches without loading the corpus.

**Approach**  
Delegate lazy grouping to itertools.batched.

**Complete Python code**

```python
from itertools import batched
from collections.abc import Iterable, Iterator

def groups(ids: Iterable[int], size: int) -> Iterator[tuple[int, ...]]:
    if size < 1:
        raise ValueError("size")
    yield from batched(ids, size)

print(list(groups(range(5), 2)))
```

**Step-by-step explanation**

1. Validate size
2. Consume only one batch at a time
3. Emit the final short batch

**Sample input**  
Five document IDs, size two

**Sample output**

```text
[(0, 1), (2, 3), (4,)]
```

**Time complexity**  
`O(n) for n items`

**Space complexity**  
`O(k) working memory for batch size k`

**Error handling**  
Reject a nonpositive size. Preserve source failures.

**Production improvements**  
Apply backpressure and checkpoint the last committed ID.

### 10 · Advanced · [p10.py](backend_lab/p10.py)

**Problem statement**  
Stream overlapping token windows without a duplicate final window.

**Approach**  
Use a rolling deque and distinguish new tokens from retained overlap.

**Complete Python code**

```python
from collections import deque

def windows(tokens, size, overlap):
    if not 0 <= overlap < size:
        raise ValueError("invalid stride")
    buf = deque()
    fresh = False
    for token in tokens:
        buf.append(token)
        fresh = True
        if len(buf) == size:
            yield tuple(buf)
            for _ in range(size-overlap):
                buf.popleft()
            fresh = False
    if fresh:
        yield tuple(buf)

assert list(windows(range(4), 4, 1)) == [(0, 1, 2, 3)]
print(list(windows(range(6), 4, 1)))
```

**Step-by-step explanation**

1. Check the stride
2. Emit full windows and discard the stride
3. Flush only if fresh input remains

**Sample input**  
IDs 0 through 5, size four, overlap one

**Sample output**

```text
[(0, 1, 2, 3), (3, 4, 5)]
```

**Time complexity**  
`O(n + w*k) for w emitted windows of up to k tokens`

**Space complexity**  
`O(k) excluding outputs`

**Error handling**  
Reject overlap outside zero through size minus one.

**Production improvements**  
Carry source offsets and count tokenizer-specific special tokens.

<a id="topic-6"></a>

## 6. Iterators

### 11 · Beginner · [p11.py](backend_lab/p11.py)

**Problem statement**  
Implement a repeatable iterable of nonempty trimmed lines.

**Approach**  
Give each traversal a fresh generator.

**Complete Python code**

```python
class Lines:
    def __init__(self, text: str):
        self.text = text

    def __iter__(self):
        for line in self.text.splitlines():
            if value := line.strip():
                yield value

source = Lines(" red\n\nblue ")
print(list(source), list(source))
```

**Step-by-step explanation**

1. Keep the original immutable text
2. Split at line boundaries
3. Ignore empty values

**Sample input**  
Two nonempty lines with one blank line, read twice

**Sample output**

```text
['red', 'blue'] ['red', 'blue']
```

**Time complexity**  
`O(c) per pass over c characters`

**Space complexity**  
`O(c) because splitlines materializes lines`

**Error handling**  
Empty text yields no results.

**Production improvements**  
Read a file lazily when inputs exceed memory.

### 12 · Advanced · [p12.py](backend_lab/p12.py)

**Problem statement**  
Iterate a paginated service with empty pages and cyclic cursors.

**Approach**  
Track visited cursors and stop only at the terminal marker.

**Complete Python code**

```python
def records(fetch):
    cursor = None
    seen = set()
    while True:
        if cursor in seen:
            raise RuntimeError("cursor cycle")
        seen.add(cursor)
        rows, cursor = fetch(cursor)
        yield from rows
        if cursor is None:
            return

pages = {None: ([1], "a"), "a": ([], "b"), "b": ([2, 3], None)}
print(list(records(pages.__getitem__)))
```

**Step-by-step explanation**

1. Start with the initial cursor
2. Yield records even if other pages are empty
3. Reject reused cursors before another fetch

**Sample input**  
Three pages with an empty middle page

**Sample output**

```text
[1, 2, 3]
```

**Time complexity**  
`O(p + n) for p pages and n items plus network time`

**Space complexity**  
`O(p + b) for cursor history and one page of b items`

**Error handling**  
Repeated cursor raises RuntimeError and transport failures propagate.

**Production improvements**  
Add page and time budgets and checkpoint only after persistence.

<a id="topic-7"></a>

## 7. Context managers

### 13 · Intermediate · [p13.py](backend_lab/p13.py)

**Problem statement**  
Temporarily bind a request ID and restore it across nested calls.

**Approach**  
Use a ContextVar reset token in a context manager.

**Complete Python code**

```python
from contextvars import ContextVar
from contextlib import contextmanager

current = ContextVar("request", default="-")

@contextmanager
def bind(value):
    token = current.set(value)
    try:
        yield
    finally:
        current.reset(token)

with bind("A"):
    try:
        with bind("B"):
            raise ValueError
    except ValueError:
        saved = current.get()
print(saved, current.get())
```

**Step-by-step explanation**

1. Bind the new ID
2. Run caller code
3. Reset the previous value in finally

**Sample input**  
Outer A and inner B with a failure

**Sample output**

```text
A -
```

**Time complexity**  
`O(1) per binding under standard context operations`

**Space complexity**  
`O(d) tokens for nesting depth d`

**Error handling**  
Restoration occurs even when caller code raises.

**Production improvements**  
Propagate context deliberately when crossing process or queue boundaries.

### 14 · Advanced · [p14.py](backend_lab/p14.py)

**Problem statement**  
Publish a text artifact atomically after successful writing.

**Approach**  
Stage a file in the target directory and replace the target on success.

**Complete Python code**

```python
from pathlib import Path
from contextlib import contextmanager
from tempfile import TemporaryDirectory, NamedTemporaryFile

@contextmanager
def publish(path: Path):
    f = NamedTemporaryFile(mode="w", encoding="utf8", dir=path.parent, delete=False)
    tmp = Path(f.name)
    try:
        with f:
            yield f
        tmp.replace(path)
    finally:
        tmp.unlink(missing_ok=True)

with TemporaryDirectory() as folder:
    p = Path(folder)/"release.txt"
    p.write_text("v1", encoding="utf8")
    try:
        with publish(p) as out:
            out.write("broken")
            raise ValueError
    except ValueError:
        assert p.read_text(encoding="utf8") == "v1"
    with publish(p) as out:
        out.write("v2")
    print(p.read_text(encoding="utf8"))
```

**Step-by-step explanation**

1. Open a temporary file
2. Close it before replacing the destination
3. Remove leftover staging files in finally

**Sample input**  
Existing v1, failed update, successful v2

**Sample output**

```text
v2
```

**Time complexity**  
`O(n) for n written bytes`

**Space complexity**  
`O(1) buffer plus O(n) staging disk`

**Error handling**  
Failed writes preserve the prior target when replacement has not occurred.

**Production improvements**  
Add durability synchronization, permission preservation and concurrent-writer policy.

<a id="topic-8"></a>

## 8. Exception handling

### 15 · Beginner · [p15.py](backend_lab/p15.py)

**Problem statement**  
Convert invalid JSON into a domain error without exposing the payload.

**Approach**  
Chain a safe public exception from the parser error.

**Complete Python code**

```python
import json

class PayloadError(ValueError):
    pass

def parse(raw: str) -> dict:
    try:
        obj = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise PayloadError("invalid object") from exc
    if not isinstance(obj, dict):
        raise PayloadError("expected object")
    return obj

try:
    parse("{bad}")
except PayloadError as exc:
    print(exc)
```

**Step-by-step explanation**

1. Parse the text
2. Catch decoding failures
3. Reject valid JSON of the wrong shape

**Sample input**  
A malformed object

**Sample output**

```text
invalid object
```

**Time complexity**  
`O(c) for c characters`

**Space complexity**  
`O(c) parser storage`

**Error handling**  
Malformed or nonobject JSON raises PayloadError.

**Production improvements**  
Limit bytes before parsing and avoid logging chained payloads.

### 16 · Advanced · [p16.py](backend_lab/p16.py)

**Problem statement**  
Report all invalid batch rows together without hiding programming errors.

**Approach**  
Collect expected validation failures in an ExceptionGroup.

**Complete Python code**

```python
def validate(rows):
    errors = []
    for i, value in enumerate(rows):
        if type(value) is not int or value < 0:
            errors.append(ValueError(f"row {i}"))
    if errors:
        raise ExceptionGroup("invalid batch", errors)

try:
    validate([4, -1, False, 2])
except* ValueError as group:
    print(len(group.exceptions), "invalid rows")
```

**Step-by-step explanation**

1. Validate each record with its index
2. Group expected failures
3. Use except* to handle only matching leaves

**Sample input**  
Values 4, negative one, false and 2

**Sample output**

```text
2 invalid rows
```

**Time complexity**  
`O(n) for n rows`

**Space complexity**  
`O(e) for e failures`

**Error handling**  
Boolean and negative values fail. Other exception types propagate.

**Production improvements**  
Use bounded diagnostics and send bad IDs to a controlled review queue.

<a id="topic-9"></a>

## 9. Type hints

### 17 · Intermediate · [p17.py](backend_lab/p17.py)

**Problem statement**  
Expose a typed read interface usable by unrelated stores.

**Approach**  
Define a structural Protocol and inject an implementation.

**Complete Python code**

```python
from typing import Protocol

class Reader(Protocol):
    def read(self, key: str) -> str | None: ...

class Store:
    def __init__(self, data: dict[str,str]):
        self.data = data

    def read(self, key: str) -> str | None:
        return self.data.get(key)

def resolve(reader: Reader, key: str) -> str:
    value = reader.read(key)
    return "missing" if value is None else value

db = Store({"a":"ok"})
print(resolve(db,"a"), resolve(db,"b"))
```

**Step-by-step explanation**

1. Describe the required method
2. Implement a memory store without inheritance
3. Handle the optional result explicitly

**Sample input**  
Read key a and absent key b

**Sample output**

```text
ok missing
```

**Time complexity**  
`O(1) expected lookup`

**Space complexity**  
`O(n) store, O(1) auxiliary`

**Error handling**  
Missing values have a clear fallback and empty strings remain valid.

**Production improvements**  
Run a static checker in CI and validate external data at runtime.

### 18 · Advanced · [p18.py](backend_lab/p18.py)

**Problem statement**  
Model a success or failure result with exhaustive handling.

**Approach**  
Use a discriminated TypedDict union and assert_never.

**Complete Python code**

```python
from typing import TypedDict, Literal, assert_never

class Success(TypedDict):
    kind: Literal["ok"]
    text: str

class Failure(TypedDict):
    kind: Literal["error"]
    status: int

def display(result: Success | Failure) -> str:
    if result["kind"] == "ok":
        return result["text"]
    if result["kind"] == "error":
        return "retry later" if result["status"] == 503 else "failed"
    assert_never(result)

print(display({"kind":"error", "status":503}))
```

**Step-by-step explanation**

1. Define two literal tags
2. Narrow the union before field access
3. Flag unhandled variants during static checking

**Sample input**  
Failure with status 503

**Sample output**

```text
retry later
```

**Time complexity**  
`O(1) for bounded fields`

**Space complexity**  
`O(1)`

**Error handling**  
Unknown tags reach assert_never. TypedDict does not validate raw JSON.

**Production improvements**  
Parse untrusted data into validated types before internal dispatch.

<a id="topic-10"></a>

## 10. AsyncIO

### 19 · Advanced · [p19.py](backend_lab/p19.py)

**Problem statement**  
Run independent embedding requests with bounded active concurrency and ordered results.

**Approach**  
Combine a semaphore with structured concurrency.

**Complete Python code**

```python
import asyncio

async def bounded(values, fn, limit):
    if limit < 1:
        raise ValueError("limit")
    sem = asyncio.Semaphore(limit)
    async def one(value):
        async with sem:
            return await fn(value)
    async with asyncio.TaskGroup() as group:
        jobs = [group.create_task(one(x)) for x in values]
    return [job.result() for job in jobs]

async def square(x):
    await asyncio.sleep(0)
    return x*x

if __name__ == "__main__":
    print(asyncio.run(bounded([3, 1, 2], square, 2)))
```

**Step-by-step explanation**

1. Reject invalid limits
2. Acquire capacity around each await
3. Read task results in submission order

**Sample input**  
Inputs 3, 1, 2 and limit two

**Sample output**

```text
[9, 1, 4]
```

**Time complexity**  
`O(n) scheduling plus service time`

**Space complexity**  
`O(n) tasks and outputs with O(k) active calls`

**Error handling**  
TaskGroup cancels siblings on failure and raises grouped errors.

**Production improvements**  
Use a bounded worker queue for millions of inputs and enforce provider deadlines.

### 20 · Expert · [p20.py](backend_lab/p20.py)

**Problem statement**  
Cancel a stalled optional lookup without losing the required result.

**Approach**  
Put a shorter timeout inside the optional task and a deadline around the group.

**Complete Python code**

```python
import asyncio

async def join(required, extra):
    async def optional():
        try:
            async with asyncio.timeout(.02):
                return await extra()
        except TimeoutError:
            return None
    async with asyncio.timeout(2):
        async with asyncio.TaskGroup() as group:
            a = group.create_task(required())
            b = group.create_task(optional())
    return a.result(), b.result()

async def lookup():
    return 42

async def slow():
    await asyncio.Event().wait()

if __name__ == "__main__":
    print(asyncio.run(join(lookup, slow)))
```

**Step-by-step explanation**

1. Launch both calls
2. Translate only the optional timeout to missing data
3. Let required failures cancel the group

**Sample input**  
Required lookup returns 42 and optional never finishes

**Sample output**

```text
(42, None)
```

**Time complexity**  
`O(1) scheduling for two calls, bounded by cooperative cancellation`

**Space complexity**  
`O(1) task state excluding responses`

**Error handling**  
External cancellation propagates. Required timeouts fail the operation.

**Production improvements**  
Pass the same absolute deadline into network clients and measure partial results.

<a id="topic-11"></a>

## 11. Multithreading

### 21 · Intermediate · [p21.py](backend_lab/p21.py)

**Problem statement**  
Fetch multiple independent blocking results with ordered output.

**Approach**  
Map an I/O-shaped function across a bounded thread pool.

**Complete Python code**

```python
from concurrent.futures import ThreadPoolExecutor

def read(key: str) -> int:
    return {"a":1, "b":2, "c":3}[key]

with ThreadPoolExecutor(max_workers=2) as pool:
    print(list(pool.map(read, ["c","a","b"], buffersize=4)))
```

**Step-by-step explanation**

1. Choose the pool size
2. Submit work with a finite buffer
3. Collect values in input order

**Sample input**  
Keys c, a, b

**Sample output**

```text
[3, 1, 2]
```

**Time complexity**  
`O(n) dispatch plus I/O, ideal balanced wall time about n/k calls`

**Space complexity**  
`O(n) output plus bounded pending work`

**Error handling**  
Consuming a failed result raises its exception. Shutdown waits for active jobs.

**Production improvements**  
Set per-client timeouts. Avoid sharing unsafe client instances.

### 22 · Expert · [p22.py](backend_lab/p22.py)

**Problem statement**  
Coalesce concurrent cache misses so only one thread loads a key.

**Approach**  
Store one Future per in-flight key under a lock.

**Complete Python code**

```python
from concurrent.futures import Future, ThreadPoolExecutor
from threading import Lock

class SingleFlight:
    def __init__(self):
        self.lock = Lock()
        self.items = {}

    def get(self, key, load):
        with self.lock:
            leader = key not in self.items
            if leader:
                self.items[key] = Future()
            job = self.items[key]
        if leader:
            try:
                job.set_result(load())
            except BaseException as exc:
                job.set_exception(exc)
                with self.lock:
                    self.items.pop(key)
                raise
        return job.result()

cache = SingleFlight()
calls = []
def load():
    calls.append(1)
    return 1

with ThreadPoolExecutor(4) as pool:
    values = list(pool.map(lambda _: cache.get("x", load), range(8)))
print(sum(values), len(calls))
```

**Step-by-step explanation**

1. Elect a leader atomically
2. Load outside the lock and publish the result
3. Discard a failed entry so another request can retry

**Sample input**  
Eight reads of the same key

**Sample output**

```text
8 1
```

**Time complexity**  
`O(1) expected bookkeeping per request plus wait or load`

**Space complexity**  
`O(k) for k retained keys`

**Error handling**  
Waiters receive the same failure. Recursive loading of the same key is unsupported.

**Production improvements**  
Add expiry, bounded eviction, timeout and tenant-aware keys.

<a id="topic-12"></a>

## 12. Multiprocessing

### 23 · Intermediate · [p23.py](backend_lab/p23.py)

**Problem statement**  
Parallelize a CPU-bound sum of squares using processes.

**Approach**  
Send small range descriptors to top-level workers.

**Complete Python code**

```python
from concurrent.futures import ProcessPoolExecutor
from multiprocessing import get_context

def partial(bounds):
    return sum(i*i for i in range(*bounds))

if __name__ == "__main__":
    with ProcessPoolExecutor(2, mp_context=get_context("spawn")) as pool:
        print(sum(pool.map(partial, [(0,5),(5,10)])))
```

**Step-by-step explanation**

1. Define a picklable worker
2. Guard the entry point for spawn
3. Sum partial reductions in the parent

**Sample input**  
Intervals 0 through 4 and 5 through 9

**Sample output**

```text
285
```

**Time complexity**  
`O(n) arithmetic plus startup and serialization`

**Space complexity**  
`O(p) descriptors for p chunks plus worker runtimes`

**Error handling**  
Worker exceptions propagate through map.

**Production improvements**  
Benchmark serial execution first and use larger chunks to amortize startup.

### 24 · Advanced · [p24.py](backend_lab/p24.py)

**Problem statement**  
Initialize a reusable vocabulary once per process and count known words.

**Approach**  
Use a worker initializer rather than shipping the vocabulary with every row.

**Complete Python code**

```python
from concurrent.futures import ProcessPoolExecutor
from multiprocessing import get_context

vocab = frozenset()
def init(words):
    global vocab
    vocab = frozenset(words)

def count(row):
    return sum(x in vocab for x in row.split())

if __name__ == "__main__":
    with ProcessPoolExecutor(2, mp_context=get_context("spawn"),
                             initializer=init, initargs=(["red","blue"],)) as pool:
        print(list(pool.map(count, ["red blue", "blue lime"])))
```

**Step-by-step explanation**

1. Set a process-local immutable vocabulary
2. Split each row
3. Combine counts deterministically

**Sample input**  
Vocabulary red and blue, two rows

**Sample output**

```text
[2, 1]
```

**Time complexity**  
`O(c + p*v) expected for c characters, p workers and vocabulary size v`

**Space complexity**  
`O(p*v + n) including n output counts and per-worker vocabulary`

**Error handling**  
Initializer failure breaks the pool. Errors surface when results are consumed.

**Production improvements**  
Avoid copying large neural weights into every process. Use a dedicated inference service.

<a id="topic-13"></a>

## 13. Pydantic

### 25 · Intermediate · [p25.py](backend_lab/p25.py)

**Problem statement**  
Validate a strict generation request and reject unexpected parameters.

**Approach**  
Use Pydantic v2 field bounds and whitespace normalization.

**Complete Python code**

```python
from pydantic import BaseModel, ConfigDict, Field, ValidationError

class Request(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True, str_strip_whitespace=True)
    prompt: str = Field(min_length=1, max_length=4096)
    max_tokens: int = Field(ge=1, le=512)

try:
    Request(prompt=" ", max_tokens=True)
except ValidationError as exc:
    assert exc.error_count() == 2
r = Request.model_validate({"prompt":" Hello ","max_tokens":16})
print(r.prompt, r.max_tokens)
```

**Step-by-step explanation**

1. Strip text
2. Require a nonempty prompt and bounded integer
3. Reject undeclared fields

**Sample input**  
Prompt Hello and max_tokens 16

**Sample output**

```text
Hello 16
```

**Time complexity**  
`O(c) input processing`

**Space complexity**  
`O(c) normalized field storage`

**Error handling**  
ValidationError rejects booleans masquerading as integers and blank prompts.

**Production improvements**  
Apply a true tokenizer limit and redact rejected inputs from logs.

### 26 · Advanced · [p26.py](backend_lab/p26.py)

**Problem statement**  
Enforce that a grounded answer has evidence and abstention has none.

**Approach**  
Use an after-model validator for cross-field invariants.

**Complete Python code**

```python
from typing import Literal, Self, Annotated
from pydantic import BaseModel, ConfigDict, Field, model_validator

class Outcome(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True, str_strip_whitespace=True)
    status: Literal["answered","abstain"]
    sources: list[Annotated[str, Field(min_length=1)]]

    @model_validator(mode="after")
    def consistent(self) -> Self:
        if bool(self.sources) != (self.status == "answered"):
            raise ValueError("evidence mismatch")
        if len(self.sources) != len(set(self.sources)):
            raise ValueError("duplicate citation")
        return self

print(Outcome(status="answered", sources=["P7"]).model_dump_json())
```

**Step-by-step explanation**

1. Validate the status and list types
2. Check that citations exist exactly for answered records
3. Reject duplicates

**Sample input**  
answered with source P7

**Sample output**

```text
{"status":"answered","sources":["P7"]}
```

**Time complexity**  
`O(n) expected for n fixed-size IDs`

**Space complexity**  
`O(n) set`

**Error handling**  
Missing, duplicate or blank citations raise validation errors.

**Production improvements**  
Verify source visibility and claim support in a separate service.

<a id="topic-14"></a>

## 14. FastAPI

### 27 · Intermediate · [p27.py](backend_lab/p27.py)

**Problem statement**  
Build a FastAPI prediction endpoint with a public response schema.

**Approach**  
Use request validation and response filtering.

**Complete Python code**

```python
from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field

class Input(BaseModel):
    text: str = Field(min_length=1, max_length=500)

class Output(BaseModel):
    label: str

app = FastAPI()
@app.post("/predict", response_model=Output)
def predict(item: Input):
    label = "billing" if "refund" in item.text.lower() else "review"
    return {"label":label, "internal":"debug"}

with TestClient(app) as c:
    assert c.post("/predict", json={}).status_code == 422
    r = c.post("/predict", json={"text":"refund"})
    print(r.status_code, r.json())
```

**Step-by-step explanation**

1. Declare input and output models
2. Return an internal diagnostic alongside a label
3. Verify the client receives only the public field

**Sample input**  
POST /predict with text refund

**Sample output**

```text
200 {'label': 'billing'}
```

**Time complexity**  
`O(c) for c input characters`

**Space complexity**  
`O(c) request and normalized text`

**Error handling**  
Invalid payloads return 422 automatically.

**Production improvements**  
Replace the heuristic with a bounded model client and record release ID separately.

### 28 · Advanced · [p28.py](backend_lab/p28.py)

**Problem statement**  
Create one model resource per application lifespan and release it on shutdown.

**Approach**  
Use an async context manager and app state.

**Complete Python code**

```python
from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from fastapi.testclient import TestClient

@asynccontextmanager
async def lifespan(app):
    app.state.model = {"version":"v1"}
    try:
        yield
    finally:
        app.state.model = None

app = FastAPI(lifespan=lifespan)
@app.get("/version")
async def version(request: Request):
    return request.app.state.model["version"]

with TestClient(app) as client:
    versions = [client.get("/version").json() for _ in range(2)]
assert app.state.model is None
print(*versions, "closed")
```

**Step-by-step explanation**

1. Load the fixture at startup
2. Serve requests using the same instance
3. Clear it in finally and test shutdown

**Sample input**  
Two requests to /version

**Sample output**

```text
v1 v1 closed
```

**Time complexity**  
`O(1) per lookup plus one startup load`

**Space complexity**  
`O(m) per worker for model size m`

**Error handling**  
A startup failure prevents serving. Cleanup runs on normal shutdown.

**Production improvements**  
Close real clients explicitly and size memory per process.

<a id="topic-15"></a>

## 15. REST APIs

### 29 · Intermediate · [p29.py](backend_lab/p29.py)

**Problem statement**  
Implement keyset pagination for sorted unique integer IDs.

**Approach**  
Use binary search to locate the first item strictly after the cursor.

**Complete Python code**

```python
from bisect import bisect_right

def page(ids, after, limit):
    if not 1 <= limit <= 100:
        raise ValueError("limit")
    start = 0 if after is None else bisect_right(ids, after)
    rows = ids[start:start+limit+1]
    cursor = rows[limit-1] if len(rows)>limit else None
    return rows[:limit], cursor

print(page([1,4,7,9], 1, 2))
```

**Step-by-step explanation**

1. Validate limit
2. Find insertion point
3. Fetch one extra item to detect a next page

**Sample input**  
IDs 1, 4, 7, 9 after 1 with limit two

**Sample output**

```text
([4, 7], 7)
```

**Time complexity**  
`O(log n + k) for page size k`

**Space complexity**  
`O(k) output and lookahead`

**Error handling**  
Limit outside 1 to 100 is rejected. Exhaustion returns no next cursor.

**Production improvements**  
Use a database index with a stable tie-breaker and scope cursors to authorized queries.

### 30 · Expert · [p30.py](backend_lab/p30.py)

**Problem statement**  
Prevent lost REST updates with an exact version precondition.

**Approach**  
Use a lock-protected compare-and-swap and a strong ETag for a single resource.

**Complete Python code**

```python
from threading import Lock
from fastapi import FastAPI, Header, HTTPException, Response
from fastapi.testclient import TestClient
from pydantic import BaseModel

class Body(BaseModel):
    value: str

app = FastAPI()
lock = Lock()
state = {"version":1, "value":"old"}

@app.put("/prompt")
def update(body: Body, response: Response, if_match: str | None = Header(None)):
    with lock:
        if if_match is None:
            raise HTTPException(428)
        if if_match != f'"{state["version"]}"':
            raise HTTPException(412)
        state.update(value=body.value, version=state["version"]+1)
        response.headers["ETag"] = f'"{state["version"]}"'
        return dict(state)

with TestClient(app) as c:
    headers = {"If-Match":'"1"'}
    codes = [c.put("/prompt",headers=headers,json={"value":v}).status_code
             for v in ["first","second"]]
    print(*codes)
```

**Step-by-step explanation**

1. Read the current version
2. Require one exact If-Match value
3. Update and advance the version atomically

**Sample input**  
Two PUT requests with the same version

**Sample output**

```text
200 412
```

**Time complexity**  
`O(c) for c body characters`

**Space complexity**  
`O(c) for the stored value`

**Error handling**  
Missing precondition yields 428 and stale values yield 412.

**Production improvements**  
Use a transactional database revision across workers. Define support for list and wildcard validators separately.

<a id="topic-16"></a>

## 16. WebSockets

### 31 · Intermediate · [p31.py](backend_lab/p31.py)

**Problem statement**  
Build a WebSocket endpoint that acknowledges messages with sequence numbers.

**Approach**  
Use a connection-local counter and handle disconnects explicitly.

**Complete Python code**

```python
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.testclient import TestClient

app = FastAPI()
@app.websocket("/events")
async def events(ws: WebSocket):
    await ws.accept()
    seq = 0
    try:
        while True:
            text = await ws.receive_text()
            seq += 1
            await ws.send_json({"seq":seq, "length":len(text)})
    except WebSocketDisconnect:
        return

with TestClient(app) as c, c.websocket_connect("/events") as ws:
    ids = []
    for msg in ("red","blue"):
        ws.send_text(msg)
        ids.append(ws.receive_json()["seq"])
    print(ids)
```

**Step-by-step explanation**

1. Accept the socket
2. Receive each text frame
3. Send a numbered JSON acknowledgment

**Sample input**  
Messages red and blue

**Sample output**

```text
[1, 2]
```

**Time complexity**  
`O(c) total bytes processed`

**Space complexity**  
`O(m) for largest frame`

**Error handling**  
Client disconnect ends the loop. Text-only protocol assumed.

**Production improvements**  
Authenticate before accepting, validate Origin and bound frame size.

### 32 · Expert · [p32.py](backend_lab/p32.py)

**Problem statement**  
Disconnect a slow WebSocket consumer when its outbound queue is full.

**Approach**  
Separate nonblocking producer admission from a bounded send coroutine.

**Complete Python code**

```python
import asyncio
from fastapi import FastAPI, WebSocket
from fastapi.testclient import TestClient
from starlette.websockets import WebSocketDisconnect

app = FastAPI()

async def pump(send):
    q = asyncio.Queue(maxsize=2)
    async def consume():
        while True:
            item = await q.get()
            try:
                async with asyncio.timeout(1):
                    await send(item)
            finally:
                q.task_done()
    consumer = asyncio.create_task(consume())
    try:
        for item in ("A","B","C","D"):
            q.put_nowait(item)
            await asyncio.sleep(0)
        async with asyncio.timeout(2):
            await q.join()
        return 1000
    except (asyncio.QueueFull, TimeoutError):
        return 1013
    finally:
        consumer.cancel()
        await asyncio.gather(consumer, return_exceptions=True)

@app.websocket("/burst")
async def burst(ws: WebSocket):
    await ws.accept()
    code = await pump(ws.send_text)
    await ws.close(code=code)

async def controlled():
    seen = []
    async def fast(x):
        seen.append(x)
    async def blocked(x):
        await asyncio.Event().wait()
    assert await pump(fast) == 1000 and seen == list("ABCD")
    assert await pump(blocked) == 1013

if __name__ == "__main__":
    asyncio.run(controlled())
    with TestClient(app) as client, client.websocket_connect("/burst") as ws:
        try:
            received = []
            while True:
                received.append(ws.receive_text())
        except WebSocketDisconnect as exc:
            assert exc.code in (1000, 1013)
            if exc.code == 1000:
                assert received == list("ABCD")
    print(1013)
```

**Step-by-step explanation**

1. Offer messages without unbounded buffering
2. Signal overload when capacity runs out
3. Close with a retry-later code or send with a deadline

**Sample input**  
Four events with a two-slot queue, an immediate sender and a separately blocked sender. Print the verified overload code.

**Sample output**

```text
1013
```

**Time complexity**  
`O(n) offers for n events`

**Space complexity**  
`O(k*m) for k messages of maximum size m`

**Error handling**  
The controlled sender fixture proves overflow. A real network also requires disconnect, cancellation and send-error handling. The fast control and blocked fixture use the same queue capacity.

**Production improvements**  
Persist resumable sequence IDs before dropping loss-sensitive messages.

<a id="topic-17"></a>

## 17. Streaming

### 33 · Intermediate · [p33.py](backend_lab/p33.py)

**Problem statement**  
Decode a UTF-8 text stream whose chunks can split a character.

**Approach**  
Use the standard incremental decoder rather than decoding each chunk separately.

**Complete Python code**

```python
import codecs

def decode(chunks):
    decoder = codecs.getincrementaldecoder("utf-8")()
    for block in chunks:
        if text := decoder.decode(block):
            yield text
    if tail := decoder.decode(b"", final=True):
        yield tail

print("".join(decode([b"A\xe2", b"\x82", b"\xacB"])))
```

**Step-by-step explanation**

1. Create a strict decoder
2. Feed fragments while preserving incomplete bytes
3. Flush at end to detect truncated input

**Sample input**  
The bytes for A€B split inside the euro sign

**Sample output**

```text
A€B
```

**Time complexity**  
`O(b) for b bytes`

**Space complexity**  
`O(m) for the largest output fragment plus constant decoder state`

**Error handling**  
Invalid or incomplete UTF-8 raises UnicodeDecodeError.

**Production improvements**  
Apply byte limits and handle stream cancellation before buffering output.

### 34 · Advanced · [p34.py](backend_lab/p34.py)

**Problem statement**  
Send model deltas as SSE without allowing embedded newlines to create extra events.

**Approach**  
Encode each delta as JSON inside one data field.

**Complete Python code**

```python
import json
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from fastapi.testclient import TestClient

app = FastAPI()
def frames():
    for i, delta in enumerate(["line\nbreak","ok"], 1):
        data = json.dumps({"delta":delta})
        yield f"id: {i}\ndata: {data}\n\n"

@app.get("/stream")
def stream():
    return StreamingResponse(frames(), media_type="text/event-stream")

with TestClient(app) as c:
    body = c.get("/stream").text
    events = body.strip().split("\n\n")
    print(len(events), "\\n" in events[0])
```

**Step-by-step explanation**

1. Assign event IDs
2. Serialize text with escaped line breaks
3. Emit an empty line after each event

**Sample input**  
Two fragments, first containing a newline

**Sample output**

```text
2 True
```

**Time complexity**  
`O(c) for c serialized characters`

**Space complexity**  
`O(m) production frame, O(c) in the buffered test`

**Error handling**  
A disconnected client needs independent cleanup. Serialization failures terminate the generator.

**Production improvements**  
Disable proxy buffering, cancel upstream work and distinguish partial completion.

<a id="topic-18"></a>

## 18. LLM API integration

### 35 · Advanced · [p35.py](backend_lab/p35.py)

**Problem statement**  
Use the OpenAI Responses client to extract completed text and reject incomplete responses.

**Approach**  
Inject a local HTTP transport into the actual SDK.

**Complete Python code**

```python
import json
import httpx
from openai import OpenAI

def mock(req):
    assert req.url.path == "/v1/responses"
    assert json.loads(req.content)["input"] == "Hello"
    return httpx.Response(200, json={
        "id":"resp_demo","object":"response","status":"completed",
        "created_at":1,"model":"fixture",
        "output":[{"type":"message","role":"assistant","id":"msg_demo",
                   "status":"completed","content":[{"type":"output_text",
                   "text":"Hello back","annotations":[]}]}]})

def complete(client, prompt):
    r = client.responses.create(model="fixture", input=prompt, store=False)
    if r.status != "completed" or not r.output_text:
        raise RuntimeError("no complete text")
    return r.output_text

with OpenAI(api_key="test-only", base_url="https://fixture.invalid/v1",
            http_client=httpx.Client(transport=httpx.MockTransport(mock)),
            max_retries=0, timeout=5) as client:
    print(complete(client, "Hello"))
```

**Step-by-step explanation**

1. Assert the request contract
2. Return a synthetic completed response
3. Check completion and output text before returning

**Sample input**  
Prompt Hello with a simulated provider

**Sample output**

```text
Hello back
```

**Time complexity**  
`O(p + r) serialization for prompt and result plus provider time`

**Space complexity**  
`O(p + r) buffered request and response`

**Error handling**  
SDK errors propagate. Empty, refused-only or incomplete results fail the text contract.

**Production improvements**  
Use a managed secret, approved model ID and explicit refusal handling for live use.

### 36 · Expert · [p36.py](backend_lab/p36.py)

**Problem statement**  
Retry a read-only inference request without exceeding one total time budget.

**Approach**  
Use monotonic time and an injected sleeper for deterministic tests.

**Complete Python code**

```python
import time

def ask(call, budget, clock=time.monotonic, sleep=time.sleep):
    end = clock()+budget
    for attempt in range(3):
        left = end-clock()
        if left <= 0:
            break
        try:
            answer = call(left)
        except (ConnectionError, TimeoutError):
            delay = 0.1 * 2**attempt
            if attempt == 2 or clock()+delay >= end:
                raise
            sleep(delay)
        else:
            if clock() <= end:
                return answer
            break
    raise TimeoutError("deadline")

now = [0.]
calls = []
def provider(timeout):
    calls.append(timeout)
    if len(calls)==1:
        raise ConnectionError
    return "ok"

print(ask(provider,3,lambda:now[0],lambda d:now.__setitem__(0,now[0]+d)),len(calls))
```

**Step-by-step explanation**

1. Compute one deadline
2. Pass the remaining timeout to each attempt
3. Retry transient failures only when backoff fits

**Sample input**  
One connection failure then a successful reply within three seconds

**Sample output**

```text
ok 2
```

**Time complexity**  
`O(a) attempts with a cooperative deadline`

**Space complexity**  
`O(1) bookkeeping`

**Error handling**  
Unexpected exceptions propagate. Expired requests raise TimeoutError.

**Production improvements**  
Honor Retry-After, add jitter, disable nested retries and account for duplicate billing.

<a id="topic-19"></a>

## 19. Embeddings

### 37 · Intermediate · [p37.py](backend_lab/p37.py)

**Problem statement**  
Mean-pool token embeddings while ignoring padding and normalize the result.

**Approach**  
Select valid token rows before averaging.

**Complete Python code**

```python
import numpy as np

def pool(tokens, mask):
    x = np.asarray(tokens, dtype=float)
    keep = np.asarray(mask, dtype=bool)
    if x.ndim != 2 or keep.shape != (len(x),) or not keep.any():
        raise ValueError("bad mask")
    v = x[keep].mean(axis=0)
    norm = np.linalg.norm(v)
    if not np.isfinite(norm) or norm == 0:
        raise ValueError("bad vector")
    return v/norm

print(pool([[3,0],[0,4],[99,99]],[1,1,0]).tolist())
```

**Step-by-step explanation**

1. Convert arrays to finite floating values
2. Validate mask dimensions and remove padding
3. Divide the pooled vector by its length

**Sample input**  
Tokens [3,0], [0,4], padding [99,99]

**Sample output**

```text
[0.6, 0.8]
```

**Time complexity**  
`O(n*d) for n tokens and width d`

**Space complexity**  
`O(n*d) for the selected rows`

**Error handling**  
Reject empty masks, nonfinite pooled values or zero length.

**Production improvements**  
Use the pooling method specified by the actual encoder and batch with attention masks.

### 38 · Advanced · [p38.py](backend_lab/p38.py)

**Problem statement**  
Compute exact cosine top-k without sorting the entire corpus.

**Approach**  
Keep only the best k scored rows in a heap.

**Complete Python code**

```python
from heapq import nlargest
from math import hypot, isfinite

def unit(v):
    length = hypot(*v)
    if not length or not isfinite(length):
        raise ValueError("invalid vector")
    return [x/length for x in v]

def search(q, rows, k):
    if k < 1:
        raise ValueError("k")
    q = unit(q)
    def scored():
        for i, (key, v) in enumerate(rows):
            score = sum(a*b for a,b in zip(q,unit(v),strict=True))
            yield score,-i,key
    return [key for _,_,key in nlargest(k,scored())]

print(search([1,0],[("a",[1,0]),("b",[-1,0]),("c",[1,1])],2))
```

**Step-by-step explanation**

1. Normalize the query
2. Validate each document vector
3. Use original order as deterministic tie-breaker

**Sample input**  
Query [1,0] with documents a, b and c, k two

**Sample output**

```text
['a', 'c']
```

**Time complexity**  
`O(n*d + n log(k+1)) for n vectors of width d`

**Space complexity**  
`O(k + d) auxiliary assuming streaming input`

**Error handling**  
Reject zero, nonfinite or dimension-mismatched vectors.

**Production improvements**  
Use vectorized block scoring and compare ANN recall against the exact list.

<a id="topic-20"></a>

## 20. Vector database integration

### 39 · Advanced · [p39.py](backend_lab/p39.py)

**Problem statement**  
Query an isolated Chroma collection using precomputed vectors and a tenant filter.

**Approach**  
Supply vectors directly so no model download is needed.

**Complete Python code**

```python
from uuid import uuid4
from chromadb import EphemeralClient
from chromadb.config import Settings

client = EphemeralClient(Settings(anonymized_telemetry=False))
name = "docs-"+uuid4().hex
db = client.create_collection(name, embedding_function=None)
try:
    db.add(ids=["n1","s1"], embeddings=[[0.8,0.2],[1.,0.]],
           metadatas=[{"tenant":"north"},{"tenant":"south"}])
    result = db.query(query_embeddings=[[1.,0.]], n_results=1,
                      where={"tenant":"north"}, include=["metadatas"])
    if any(m["tenant"]!="north" for m in result["metadatas"][0]):
        raise PermissionError
    print(result["ids"][0])
finally:
    client.delete_collection(name)
```

**Step-by-step explanation**

1. Create a disposable collection
2. Insert two scoped records
3. Apply the tenant predicate inside the query and verify returned scope

**Sample input**  
Tenant north, nearest global record belongs to south

**Sample output**

```text
['n1']
```

**Time complexity**  
`O(n*d) raw ingestion plus index work. Search cost is backend dependent`

**Space complexity**  
`O(n*d) vector payload plus index overhead`

**Error handling**  
Reject a scope mismatch and delete the fixture collection in finally.

**Production improvements**  
Resolve identity in a trusted service and test high-selectivity recall and isolation.

### 40 · Expert · [p40.py](backend_lab/p40.py)

**Problem statement**  
Replace an embedding index with a verified snapshot without returning mixed revisions.

**Approach**  
Build a new Chroma collection and publish one immutable encoder-index pair.

**Complete Python code**

```python
from threading import Lock
from uuid import uuid4
from chromadb import EphemeralClient
from chromadb.config import Settings

client = EphemeralClient(Settings(anonymized_telemetry=False))
lock = Lock()
names = []
def build(version, encode):
    name = "snap-"+uuid4().hex
    col = client.create_collection(name, embedding_function=None)
    names.append(name)
    ids = ["cat","dog"]
    col.upsert(ids=ids, embeddings=[encode(i) for i in ids])
    pair = (version, encode, col)
    if col.count()!=2 or lookup(pair,"cat")!="cat":
        raise RuntimeError("bad snapshot")
    return pair

def lookup(pair, word):
    _, encode, col = pair
    return col.query(query_embeddings=[encode(word)], n_results=1)["ids"][0][0]

try:
    active = build("v1", lambda w:[1.,0.] if w=="cat" else [0.,1.])
    new = build("v2", lambda w:[0.,1.] if w=="cat" else [1.,0.])
    with lock:
        active = new
    with lock:
        pinned = active
    print(pinned[0], lookup(pinned,"cat"))
finally:
    for name in names:
        client.delete_collection(name)
```

**Step-by-step explanation**

1. Keep a revision-specific encoder
2. Verify indexed count and a known query
3. Swap the reference under a lock while retaining the prior index

**Sample input**  
Two versions with swapped embedding coordinates

**Sample output**

```text
v2 cat
```

**Time complexity**  
`O(n*d) encoding payload plus backend index build and query costs`

**Space complexity**  
`Two sets of vectors and indexes during cutover`

**Error handling**  
Failed validation prevents publication. Readers capture a consistent pair.

**Production improvements**  
Use a durable manifest, replay concurrent changes and wait for old readers before retiring the prior generation.

<a id="topic-21"></a>

## 21. RAG implementation

### 41 · Intermediate · [p41.py](backend_lab/p41.py)

**Problem statement**  
Build an offline retrieval and extractive answer baseline that returns a citation or abstains.

**Approach**  
Rank authorized passages by term overlap and quote the best match.

**Complete Python code**

```python
def answer(question, allowed):
    wanted = set(question.casefold().split())
    score, best = 0, "insufficient"
    for key, text in allowed:
        common = len(wanted & set(text.casefold().split()))
        if common > score and common*2 >= len(wanted):
            best = f"{key}: {text}"
            score = common
    return best

docs = [("P1","Return window 30 days."),("P2","Shipping takes time.")]
assert answer("warranty",docs)=="insufficient"
print(answer("return window",docs))
```

**Step-by-step explanation**

1. Tokenize the query
2. Require minimum coverage
3. Return the selected source and text

**Sample input**  
Question return window and two short passages

**Sample output**

```text
P1: Return window 30 days.
```

**Time complexity**  
`O(c) expected for total text and query characters using set intersections`

**Space complexity**  
`O(q + m) for query and largest passage vocabularies`

**Error handling**  
No matches produce insufficient. This heuristic cannot verify entailment.

**Production improvements**  
Replace overlap with a trained retriever and evaluate unsupported answers independently.

### 42 · Expert · [p42.py](backend_lab/p42.py)

**Problem statement**  
Implement hybrid RAG with rank fusion, bounded evidence and verified citations.

**Approach**  
Fuse two preauthorized ranking lists and inject a generator that must quote a selected source.

**Complete Python code**

```python
from collections import Counter

def rag(lists, docs, budget, generate):
    scores = Counter()
    for hits in lists:
        for rank, key in enumerate(dict.fromkeys(hits),1):
            if key in docs:
                scores[key] += 1/(60+rank)
    chosen = {}
    for key in sorted(scores, key=lambda k:(-scores[k],k)):
        size = len(docs[key].split())
        if 0 < size <= budget:
            chosen[key] = docs[key]
            budget -= size
    if not chosen:
        return "insufficient"
    key, quote = generate(chosen)
    if key not in chosen or not quote.strip() or quote not in chosen[key]:
        raise ValueError("unsupported quote")
    return f"{key}: {quote}"

docs = {"A":"wrong period","B":"Returns 30 days","C":"another rule"}
print(rag([["A","B"],["C","B"]],docs,3,lambda ctx:("B","30 days")))
```

**Step-by-step explanation**

1. Deduplicate within each retriever
2. Pack by fused rank within a word budget
3. Check source ID and exact quotation before display

**Sample input**  
Two rankings sharing B and a three-word budget

**Sample output**

```text
B: 30 days
```

**Time complexity**  
`O(h + u log u + c) for h hits, u unique IDs and c scanned text, excluding generation`

**Space complexity**  
`O(u + c) including selected evidence`

**Error handling**  
Empty evidence abstains and unverified quotes raise ValueError.

**Production improvements**  
Use token budgeting, validate claim meaning and enforce source access again at presentation.

<a id="topic-22"></a>

## 22. Agent implementation

### 43 · Advanced · [p43.py](backend_lab/p43.py)

**Problem statement**  
Implement a bounded read-only agent that chooses its next action from observations.

**Approach**  
Inject the decision policy and allow one scoped lookup operation.

**Complete Python code**

```python
def run(decide, allowed, limit=4):
    evidence = {}
    for _ in range(limit):
        action, key = decide(dict(evidence))
        if action=="finish":
            return evidence.get(key,"review")
        if action!="lookup" or key not in allowed or key in evidence:
            return "review"
        evidence[key] = allowed[key]
    return "limit"

def policy(facts):
    return ("finish" if "A" in facts else "lookup"), "A"

assert run(lambda _:("lookup","A"),{"A":"x"})=="review"
print(run(policy,{"A":"shipped"}))
```

**Step-by-step explanation**

1. Start with empty evidence
2. Reject unavailable or repeated actions
3. Finish from recorded observations only

**Sample input**  
A policy requesting order A then finishing

**Sample output**

```text
shipped
```

**Time complexity**  
`O(s²) worst case for copying growing evidence over s steps, plus tool and policy costs`

**Space complexity**  
`O(s) stored observations of bounded size`

**Error handling**  
Invalid actions, cycles and budget exhaustion end safely.

**Production improvements**  
Use typed model outputs, enforce deadlines and persist verified tool receipts.

### 44 · Expert · [p44.py](backend_lab/p44.py)

**Problem statement**  
Recover an agent write after a lost reply without repeating the effect.

**Approach**  
Separate the workflow record from a simulated idempotent service keyed by operation.

**Complete Python code**

```python
ledger, receipts = {}, {}

def service(op, amount, lose):
    if op in receipts:
        if receipts[op] != amount:
            raise ValueError("payload conflict")
        return "confirmed"
    receipts[op] = amount
    if lose:
        raise TimeoutError
    return "confirmed"

def execute(op, amount, lose=False):
    prior, status = ledger.setdefault(op,(amount,"pending"))
    if prior != amount:
        raise ValueError("changed action")
    if status=="pending":
        status = service(op, amount, lose)
        ledger[op] = amount, status
    return status

try:
    execute("op1",20,True)
except TimeoutError:
    assert ledger["op1"][1]=="pending"
print(execute("op1",20),len(receipts))
```

**Step-by-step explanation**

1. Record intent
2. Commit remotely before simulating timeout
3. Retry with the same key and identical payload

**Sample input**  
Operation op1 for 20 units delivered twice

**Sample output**

```text
confirmed 1
```

**Time complexity**  
`O(1) expected per in-memory lookup`

**Space complexity**  
`O(n) records across n operations`

**Error handling**  
Changed payloads are rejected. Ambiguous operations require reconciliation.

**Production improvements**  
Use a durable ledger and transactional downstream deduplication. Local dictionaries cannot survive restart.

<a id="topic-23"></a>

## 23. Tool calling

### 45 · Intermediate · [p45.py](backend_lab/p45.py)

**Problem statement**  
Dispatch model-proposed tool arguments through an allowlisted function.

**Approach**  
Bind identity in application code and validate arguments before reading.

**Complete Python code**

```python
from pydantic import BaseModel, ConfigDict, Field

class Args(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    order: int = Field(gt=0)

def dispatch(name, raw, tenant, db):
    if name != "lookup":
        raise PermissionError("tool unavailable")
    args = Args.model_validate(raw)
    return db.get((tenant,args.order),"unavailable")

print(dispatch("lookup",{"order":7},"north",{("north",7):"ready"}))
```

**Step-by-step explanation**

1. Reject unknown names
2. Validate exact fields and ID type
3. Scope the query by tenant

**Sample input**  
lookup order 7 as north

**Sample output**

```text
ready
```

**Time complexity**  
`O(c) validation for c input characters plus expected constant lookup`

**Space complexity**  
`O(c) validated input`

**Error handling**  
Unknown operations and extra identity fields fail closed.

**Production improvements**  
Audit authorization outcomes and restrict tool visibility per task.

### 46 · Expert · [p46.py](backend_lab/p46.py)

**Problem statement**  
Reassemble interleaved tool arguments and reject incomplete or oversized calls.

**Approach**  
Maintain separate bounded buffers indexed by provider call ID.

**Complete Python code**

```python
import json

def collect(events):
    buffers, done = {}, {}
    total = 0
    for i, (key, fragment, final) in enumerate(events):
        if i>=1000 or not isinstance(key,str) or not 0<len(key)<=64:
            raise ValueError("event limit or key")
        if key in done or type(final) is not bool or not isinstance(fragment,str):
            raise ValueError("invalid event")
        total += len(fragment.encode())
        if total>8192:
            raise ValueError("too large")
        buffers.setdefault(key,[]).append(fragment)
        if final:
            value = json.loads("".join(buffers.pop(key)))
            if type(value) is not dict:
                raise ValueError("object needed")
            done[key] = value
    if buffers:
        raise ValueError("incomplete")
    return done

print(collect([("x",'{"n":',False),("y",'{"n":2}',True),("x","1}",True)]))
```

**Step-by-step explanation**

1. Check event shape and size
2. Preserve per-call fragment order
3. Parse only after a terminal event and reject trailing fragments

**Sample input**  
Two interleaved JSON objects with IDs x and y

**Sample output**

```text
{'y': {'n': 2}, 'x': {'n': 1}}
```

**Time complexity**  
`O(b) for b total characters assuming bounded JSON depth`

**Space complexity**  
`O(b) within explicit count and byte limits`

**Error handling**  
Duplicate completions, invalid shapes or missing terminal markers raise errors.

**Production improvements**  
Check duplicate JSON keys, provider ordering guarantees and schemas before actual execution.

<a id="topic-24"></a>

## 24. MCP server implementation

### 47 · Advanced · [p47.py](backend_lab/p47.py)

**Problem statement**  
Register an MCP inventory tool and invoke it through the official Python SDK.

**Approach**  
Use MCPServer and an in-process Client from mcp 2.4.1.

**Complete Python code**

```python
import asyncio
from mcp import Client
from mcp.server import MCPServer

app = MCPServer("warehouse")
@app.tool()
def stock(sku: str) -> dict[str, int]:
    """Read a fixture stock level."""
    if sku != "A":
        raise ValueError("unavailable")
    return {"available":3}

async def main():
    async with Client(app) as client:
        tools = await client.list_tools()
        name = next(t.name for t in tools.tools if t.name=="stock")
        r = await client.call_tool(name, {"sku":"A"})
        if r.is_error:
            raise RuntimeError("lookup failed")
        print(name, r.structured_content["available"])

if __name__ == "__main__":
    asyncio.run(main())
```

**Step-by-step explanation**

1. Register a typed function
2. Discover tools through the client
3. Inspect structured output for the selected SKU

**Sample input**  
Tool stock with SKU A

**Sample output**

```text
stock 3
```

**Time complexity**  
`O(t) to scan t tool definitions plus expected constant lookup`

**Space complexity**  
`O(t) discovery payload for bounded schemas`

**Error handling**  
Unknown SKU raises a tool error. The caller checks is_error.

**Production improvements**  
Bind access through authenticated service scope and test the deployed transport separately.

### 48 · Expert · [p48.py](backend_lab/p48.py)

**Problem statement**  
Build a scoped MCP server with a static policy resource and tenant-isolated record access.

**Approach**  
Create an isolated server for each trusted scope in a local test.

**Complete Python code**

```python
import asyncio
from mcp import Client
from mcp.server import MCPServer

def make_server(tenant):
    app = MCPServer("tickets")
    records = {("north",7):"open"}
    @app.resource("policy://support/visibility")
    def policy() -> str:
        return "Current account only"
    @app.tool()
    def ticket(number: int) -> dict[str,str]:
        """Read a scoped ticket status."""
        return {"status":records.get((tenant,number),"unavailable")}
    return app

async def main():
    results = []
    for tenant in ["north","south"]:
        async with Client(make_server(tenant)) as client:
            result = await client.call_tool("ticket", {"number":7})
            if result.is_error:
                raise RuntimeError("read failed")
            results.append(result.structured_content["status"])
    print(*results)

if __name__ == "__main__":
    asyncio.run(main())
```

**Step-by-step explanation**

1. Capture tenant in a server factory
2. Expose a resource and typed lookup
3. Use two clients to verify isolation

**Sample input**  
Same ticket 7 under north and south

**Sample output**

```text
open unavailable
```

**Time complexity**  
`O(1) fixture read plus serialization proportional to response size`

**Space complexity**  
`O(n) records plus client and server objects`

**Error handling**  
Unknown records return unavailable without revealing ownership.

**Production improvements**  
For remote use resolve credentials per request and enforce downstream grants. Do not share one captured tenant across users.

<a id="topic-25"></a>

## 25. Structured outputs

### 49 · Intermediate · [p49.py](backend_lab/p49.py)

**Problem statement**  
Parse a model-generated invoice record and reject duplicate JSON keys.

**Approach**  
Reject ambiguous fields before strict Pydantic validation.

**Complete Python code**

```python
import json
from typing import Literal
from pydantic import BaseModel, ConfigDict, Field

class Invoice(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")
    cents: int = Field(gt=0)
    currency: Literal["USD","EUR"]

def unique(pairs):
    data = dict(pairs)
    if len(data) != len(pairs):
        raise ValueError("duplicate key")
    return data

def parse(raw):
    return Invoice.model_validate(json.loads(raw, object_pairs_hook=unique))

try:
    parse('{"cents":1,"cents":2,"currency":"USD"}')
except ValueError:
    pass
else:
    raise AssertionError("duplicate accepted")
r = parse('{"cents":125,"currency":"USD"}')
print(r.cents,r.currency)
```

**Step-by-step explanation**

1. Capture raw key pairs
2. Reject duplicates before dictionary construction
3. Validate positive integer cents and currency

**Sample input**  
USD invoice for 125 cents

**Sample output**

```text
125 USD
```

**Time complexity**  
`O(c) expected for c input characters`

**Space complexity**  
`O(c) parsed data`

**Error handling**  
Malformed JSON, boolean amounts and extra keys fail validation.

**Production improvements**  
Cap payload size and verify the amount against the original invoice.

### 50 · Advanced · [p50.py](backend_lab/p50.py)

**Problem statement**  
Retry structural errors once but never retry a model refusal.

**Approach**  
Distinguish provider status from validation errors.

**Complete Python code**

```python
from typing import Literal
from pydantic import BaseModel, ConfigDict, ValidationError

class Route(BaseModel):
    model_config = ConfigDict(extra="forbid")
    label: Literal["billing","delivery"]

def validated(call):
    hint = ""
    for attempt in (1,2):
        status, payload = call(hint)
        if status != "completed":
            raise RuntimeError("no usable response")
        try:
            return Route.model_validate_json(payload).label, attempt
        except ValidationError:
            hint = "Return only a valid route JSON object."
    raise ValueError("repair failed")

answers = iter([("completed",'{"label":"x"}'),("completed",'{"label":"billing"}')])
print(*validated(lambda hint: next(answers)))
```

**Step-by-step explanation**

1. Get status before parsing
2. Catch only schema errors
3. Send a fixed correction hint and stop at the limit

**Sample input**  
Invalid label followed by billing

**Sample output**

```text
billing 2
```

**Time complexity**  
`O(a*c) validation for a attempts and c characters per answer`

**Space complexity**  
`O(c) excluding provider storage`

**Error handling**  
Refusal and incomplete responses stop immediately. Persistent invalid data raises ValueError.

**Production improvements**  
Keep repair attempts in the total task budget and audit first-pass failures.

<a id="topic-26"></a>

## 26. Prompt templates

### 51 · Beginner · [p51.py](backend_lab/p51.py)

**Problem statement**  
Render a controlled prompt without reinterpreting braces in customer text.

**Approach**  
Bind a trusted template once and keep user content in its own role.

**Complete Python code**

```python
from string import Template

def messages(ticket: str):
    if not ticket.strip():
        raise ValueError("missing ticket")
    return [{"role":"system","content":"Classify the ticket."},
            {"role":"user","content":Template("Ticket: $ticket").substitute(ticket=ticket)}]

print(messages("Order {id}")[1]["content"])
```

**Step-by-step explanation**

1. Validate nonblank text
2. Bind the slot once
3. Return independent role records

**Sample input**  
Ticket text Order {id}

**Sample output**

```text
Ticket: Order {id}
```

**Time complexity**  
`O(c) for c text characters`

**Space complexity**  
`O(c) rendered text`

**Error handling**  
Reject blank input and leave inner placeholders untouched.

**Production improvements**  
Keep template editing restricted and enforce actual tool permissions downstream.

### 52 · Advanced · [p52.py](backend_lab/p52.py)

**Problem statement**  
Build a prompt that preserves mandatory sections and fits a measured input budget.

**Approach**  
Inject a counter and remeasure each fully rendered candidate.

**Complete Python code**

```python
def build(required, candidates, total, reserve, count):
    limit = total-reserve
    if reserve < 0 or count(required)>limit:
        raise ValueError("mandatory overflow")
    prompt = required
    for passage in candidates:
        trial = prompt+" "+passage
        if count(trial) <= limit:
            prompt = trial
    return prompt

print(build("policy question",["many extra words here","short fact"],
            7,2,lambda text:len(text.split())))
```

**Step-by-step explanation**

1. Reserve output capacity
2. Fail on mandatory overflow
3. Add ranked optional passages only when the entire payload fits

**Sample input**  
Budget seven units with two reserved and a word-count fixture

**Sample output**

```text
policy question short fact
```

**Time complexity**  
`O(n*c) for n candidates and maximum tested prompt length c, assuming linear counting`

**Space complexity**  
`O(c) temporary string storage`

**Error handling**  
Mandatory overflow raises ValueError and oversized optional passages are skipped.

**Production improvements**  
Use the deployed tokenizer and serialized role wrappers. Require mandatory evidence before answering.

<a id="topic-27"></a>

## 27. Memory implementation

### 53 · Beginner · [p53.py](backend_lab/p53.py)

**Problem statement**  
Retain only the last k conversation turns.

**Approach**  
Use deque with maxlen for automatic eviction.

**Complete Python code**

```python
from collections import deque

def recent(turns, k):
    if k < 1:
        raise ValueError("capacity")
    return list(deque(turns,maxlen=k))

print(recent(["first","second","third","fourth"],2))
```

**Step-by-step explanation**

1. Validate capacity
2. Append turns chronologically
3. Copy the retained window for the caller

**Sample input**  
Four turns with capacity two

**Sample output**

```text
['third', 'fourth']
```

**Time complexity**  
`O(n) for n turns`

**Space complexity**  
`O(k) references`

**Error handling**  
Nonpositive capacity is rejected.

**Production improvements**  
Keep verified constraints separately so eviction cannot remove them.

### 54 · Expert · [p54.py](backend_lab/p54.py)

**Problem statement**  
Prevent deleted preferences from returning after out-of-order events.

**Approach**  
Keep a per-user monotonic revision and retain a tombstone.

**Complete Python code**

```python
class Memory:
    def __init__(self):
        self.rows = {}

    def apply(self, key, revision, language, expiry):
        if language not in {"fr","en",None} or revision<1:
            raise ValueError("invalid record")
        old = self.rows.get(key)
        row = revision, language, expiry
        if old and old[0]==revision and old!=row:
            raise ValueError("conflicting revision")
        if old is None or old[0]<revision:
            self.rows[key] = row

    def read(self,key,now):
        _, lang, expires = self.rows.get(key,(0,None,0))
        return lang if now<expires else None

m = Memory()
a,b = ("north",1),("south",1)
for k in (a,b):
    m.apply(k,1,"fr",100)
m.apply(a,3,None,100)
m.apply(a,2,"en",100)
assert m.read(b,100) is None
print(m.read(a,50), m.read(b,50))
```

**Step-by-step explanation**

1. Key by tenant and user
2. Accept only newer records
3. Check deletion and expiry on each read

**Sample input**  
Write French at version one, delete at three, replay English at two

**Sample output**

```text
None fr
```

**Time complexity**  
`O(1) expected per operation`

**Space complexity**  
`O(u) for u identities including tombstones`

**Error handling**  
Older revisions are ignored. Same revision with different content fails.

**Production improvements**  
Use authenticated event sources, atomic conditional writes and deletion propagation.

<a id="topic-28"></a>

## 28. Evaluation

### 55 · Intermediate · [p55.py](backend_lab/p55.py)

**Problem statement**  
Compute precision at k, recall at k and reciprocal rank with repeated IDs.

**Approach**  
Count unique relevant IDs while preserving occupied rank slots.

**Complete Python code**

```python
def evaluate(ranked, relevant, k):
    if k <= 0:
        raise ValueError("k")
    gold = set(relevant)
    top = ranked[:k]
    hits = len(set(top) & gold)
    rr = next((1/i for i,x in enumerate(top,1) if x in gold), 0.)
    return hits/k, hits/len(gold) if gold else None, rr

print(evaluate(["x","a","a","b","y"],["a","b","c","d"],5))
```

**Step-by-step explanation**

1. Limit to k positions
2. Intersect with the relevance set
3. Find the first hit without reranking

**Sample input**  
Ranked x, a, a, b, y with four relevant IDs and k five

**Sample output**

```text
(0.4, 0.5, 0.5)
```

**Time complexity**  
`O(k + r) expected for r relevant IDs`

**Space complexity**  
`O(k + r)`

**Error handling**  
Reject nonpositive k. Recall is undefined with no positives.

**Production improvements**  
Evaluate filtered ground truth and add unanswerable-case scoring.

### 56 · Expert · [p56.py](backend_lab/p56.py)

**Problem statement**  
Gate an LLM rollout on paired outcome regressions in every required cohort.

**Approach**  
Aggregate wins and losses on matched cases and hold when evidence is missing.

**Complete Python code**

```python
def gate(rows, required, minimum, tolerance):
    if not required or minimum<1 or not 0<=tolerance<=1:
        raise ValueError("configuration")
    groups = {key:[0,0] for key in required}
    for key, before, after in rows:
        if type(before) is not bool or type(after) is not bool:
            raise ValueError("labels")
        if key in groups:
            groups[key][0] += 1
            groups[key][1] += int(after)-int(before)
    if any(n>=minimum and delta/n < -tolerance for n,delta in groups.values()):
        return "STOP"
    return "HOLD" if any(n<minimum for n,_ in groups.values()) else "REVIEW"

sample = [("main",False,True)]*4 + [("small",True,False)]
print(gate(sample,["main","small"],1,.1))
```

**Step-by-step explanation**

1. Group paired cases
2. Compute net gain per group
3. Block a loss beyond tolerance before considering overall gains

**Sample input**  
Four wins in main and one loss in small

**Sample output**

```text
STOP
```

**Time complexity**  
`O(n + g) for n rows and g required cohorts`

**Space complexity**  
`O(g) if only required groups are stored`

**Error handling**  
Missing cohorts return HOLD and nonboolean outcomes are rejected.

**Production improvements**  
Use independently sampled units, uncertainty intervals and separate severe-harm gates.

<a id="topic-29"></a>

## 29. Testing and mocking

### 57 · Intermediate · [p57.py](backend_lab/p57.py)

**Problem statement**  
Test a read retry without contacting a provider or sleeping.

**Approach**  
Inject a mock with sequential side effects.

**Complete Python code**

```python
from unittest.mock import Mock, call

def lookup(read, key):
    try:
        return read(key)
    except TimeoutError:
        return read(key)

fake = Mock(side_effect=[TimeoutError(), "ready"])
status = lookup(fake,"A17")
assert fake.call_args_list == [call("A17"), call("A17")]
print(status, fake.call_count)
```

**Step-by-step explanation**

1. Simulate timeout then success
2. Call the wrapper
3. Assert both requests used the same input

**Sample input**  
Key A17 with a transient timeout

**Sample output**

```text
ready 2
```

**Time complexity**  
`O(1) attempts, provider time excluded`

**Space complexity**  
`O(1) for this bounded test`

**Error handling**  
Retry only TimeoutError and allow a second failure to escape.

**Production improvements**  
Add tests for permanent denials and actual deadline handling.

### 58 · Advanced · [p58.py](backend_lab/p58.py)

**Problem statement**  
Verify cancellation closes an async provider stream without a timing race.

**Approach**  
Use explicit events and AsyncMock to observe cleanup.

**Complete Python code**

```python
import asyncio
from unittest.mock import AsyncMock

async def consume(ready, close):
    try:
        ready.set()
        await asyncio.Event().wait()
    finally:
        await close()

async def test():
    ready = asyncio.Event()
    close = AsyncMock()
    job = asyncio.create_task(consume(ready,close))
    await asyncio.wait_for(ready.wait(), timeout=2)
    job.cancel()
    try:
        await job
    except asyncio.CancelledError:
        pass
    assert job.cancelled()
    close.assert_awaited_once()
    print("closed once")

if __name__ == "__main__":
    asyncio.run(test())
```

**Step-by-step explanation**

1. Start the consumer
2. Wait until the stream is open
3. Cancel and assert close was awaited exactly once

**Sample input**  
Cancel a blocked stream

**Sample output**

```text
closed once
```

**Time complexity**  
`O(1) orchestration for one stream`

**Space complexity**  
`O(1)`

**Error handling**  
Cancellation is re-raised by the task and consumed only by the test.

**Production improvements**  
Test real disconnect propagation and cleanup deadlines with the deployed transport.

<a id="topic-30"></a>

## 30. Database integration

### 59 · Intermediate · [p59.py](backend_lab/p59.py)

**Problem statement**  
Read an order through a parameterized tenant-scoped database query.

**Approach**  
Use SQLite with a composite primary key and bound values.

**Complete Python code**

```python
import sqlite3
from contextlib import closing

def status(db, tenant, order):
    row = db.execute("SELECT state FROM orders WHERE tenant=? AND id=?",
                     (tenant,order)).fetchone()
    return row[0] if row else "unavailable"

with closing(sqlite3.connect(":memory:")) as db:
    db.execute("CREATE TABLE orders(tenant TEXT,id INT,state TEXT,PRIMARY KEY(tenant,id))")
    db.executemany("INSERT INTO orders VALUES(?,?,?)",
                   [("north",7,"ready"),("south",7,"held")])
    print(status(db,"north",7))
```

**Step-by-step explanation**

1. Create two accounts with the same order number
2. Bind the authenticated tenant and order ID
3. Return a neutral result for absent rows

**Sample input**  
Read order 7 under north

**Sample output**

```text
ready
```

**Time complexity**  
`O(log n) indexed lookup for n orders`

**Space complexity**  
`O(1) result plus O(n) database storage`

**Error handling**  
Missing rows do not reveal another customer’s data.

**Production improvements**  
Add a restricted DB role, query timeouts and server-side authorization.

### 60 · Expert · [p60.py](backend_lab/p60.py)

**Problem statement**  
Apply a tenant-scoped credit exactly once within a single SQL database.

**Approach**  
Insert a unique receipt and update the balance in the same transaction.

**Complete Python code**

```python
import sqlite3
from contextlib import closing

def credit(db, account, key, cents):
    if type(cents) is not int or cents <= 0:
        raise ValueError("amount")
    with db:
        insert = db.execute("INSERT INTO ops VALUES(?,?,?) ON CONFLICT(account,k) DO NOTHING",
                            (account,key,cents))
        if insert.rowcount:
            cur = db.execute("UPDATE balances SET amount=amount+? WHERE account=?",
                             (cents,account))
            if cur.rowcount != 1:
                raise LookupError("account")
        else:
            old = db.execute("SELECT cents FROM ops WHERE account=? AND k=?",
                             (account,key)).fetchone()[0]
            if old != cents:
                raise ValueError("conflicting operation")

with closing(sqlite3.connect(":memory:",autocommit=False)) as db:
    db.execute("CREATE TABLE ops(account TEXT,k TEXT,cents INT,PRIMARY KEY(account,k))")
    db.execute("CREATE TABLE balances(account TEXT PRIMARY KEY,amount INT)")
    db.execute("INSERT INTO balances VALUES('north:1',0)")
    db.commit()
    for _ in range(2):
        credit(db,"north:1","K",25)
    print(db.execute("SELECT amount FROM balances").fetchone()[0])
```

**Step-by-step explanation**

1. Validate amount
2. Insert or reconcile an existing receipt
3. Commit both records or roll back on error

**Sample input**  
Credit 25 twice using operation K

**Sample output**

```text
25
```

**Time complexity**  
`O(log n) index operations over n receipts plus commit cost`

**Space complexity**  
`O(1) per new receipt, O(n) retained`

**Error handling**  
A reused key with a different amount fails. Missing accounts roll back.

**Production improvements**  
A remote payment requires its own deduplication contract and reconciliation.

<a id="topic-31"></a>

## 31. Redis and queues

### 61 · Advanced · [p61.py](backend_lab/p61.py)

**Problem statement**  
Implement a Redis cache-aside lookup with tenant-aware keys and expiry.

**Approach**  
Use a redis-py-compatible client and a mock to confirm the TTL and exact key.

**Complete Python code**

```python
import json
from unittest.mock import Mock
from redis import Redis

def cached(client: Redis, tenant, item, load):
    key = json.dumps(["v1",tenant,item],separators=(",",":"))
    value = client.get(key)
    if value is None:
        value = load()
        client.set(key,value,ex=60)
    return value

client = Mock(spec=Redis)
client.get.side_effect = [None,"ready"]
load = Mock(return_value="ready")
values = [cached(client,"A",7,load) for _ in range(2)]
client.set.assert_called_once_with('["v1","A",7]',"ready",ex=60)
print(*values,load.call_count)
```

**Step-by-step explanation**

1. Encode a collision-safe tuple
2. Check for a cached value using an explicit None test
3. Load on a miss and write with expiry

**Sample input**  
First miss and second hit for tenant A, item 7

**Sample output**

```text
ready ready 1
```

**Time complexity**  
`O(c) application serialization for c key and value bytes plus network and miss work`

**Space complexity**  
`O(c) per value plus Redis storage`

**Error handling**  
Loader errors propagate. The example assumes decode_responses=True.

**Production improvements**  
Reauthorize on each hit, use grant revisions and coalesce simultaneous misses.

### 62 · Expert · [p62.py](backend_lab/p62.py)

**Problem statement**  
Consume Redis Streams messages and acknowledge only after an idempotent handler succeeds.

**Approach**  
Use consumer-group reads and stable business IDs with a simulated redelivery.

**Complete Python code**

```python
from redis import Redis
from unittest.mock import Mock

def consume(client: Redis, commit):
    batch = client.xreadgroup("workers","w1",{"jobs":">"},count=10,block=100)
    for stream, rows in batch:
        for msg_id, fields in rows:
            values = {k.decode() if isinstance(k,bytes) else k: v for k,v in fields.items()}
            commit(values["op"], values["value"])
            client.xack(stream,"workers",msg_id)

ledger = {}
def apply(key, value):
    if ledger.setdefault(key,value) != value:
        raise ValueError("payload conflict")

client = Mock(spec=Redis)
client.xreadgroup.return_value = [("jobs",[
    ("1-0",{"op":"K","value":"done"}),("2-0",{"op":"K","value":"done"})])]
consume(client,apply)
print(len(ledger),client.xack.call_count)
```

**Step-by-step explanation**

1. Read new group messages
2. Commit the business result once
3. Acknowledge each delivered stream entry afterward

**Sample input**  
Two deliveries with the same operation ID

**Sample output**

```text
1 2
```

**Time complexity**  
`O(n) expected local work and n acknowledgments for n deliveries`

**Space complexity**  
`O(n) example ledger and batch`

**Error handling**  
A failed handler leaves its message pending. This fixture injects a duplicate delivery.

**Production improvements**  
Create the group, reclaim stale pending records with XAUTOCLAIM and use a durable transactional inbox.

<a id="topic-32"></a>

## 32. Authentication and authorization

### 63 · Intermediate · [p63.py](backend_lab/p63.py)

**Problem statement**  
Enforce an account boundary and a permission check on a document read.

**Approach**  
Pass a trusted authenticated principal separately from request data.

**Complete Python code**

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class User:
    tenant: str
    grants: frozenset[str]

def read(user: User, doc: int, records):
    if "docs:read" not in user.grants:
        return "unavailable"
    return records.get((user.tenant,doc),"unavailable")

records = {("B",7):"internal"}
user = User("A",frozenset({"docs:read"}))
print(read(user,7,records))
```

**Step-by-step explanation**

1. Check read permission
2. Resolve a composite tenant and document key
3. Return the same unavailable response for forbidden and absent records

**Sample input**  
Account A requests document 7 owned by B

**Sample output**

```text
unavailable
```

**Time complexity**  
`O(1) expected dictionary and set operations for bounded IDs`

**Space complexity**  
`O(1) auxiliary`

**Error handling**  
Absent or forbidden resources have the same public response.

**Production improvements**  
Enforce identity and visibility at the data layer and audit denials without logging document contents.

### 64 · Expert · [p64.py](backend_lab/p64.py)

**Problem statement**  
Verify a signed access token with fixed issuer and audience before checking scope.

**Approach**  
Use PyJWT with a pinned algorithm and a fresh local test key.

**Complete Python code**

```python
import secrets
import time
import jwt

key = secrets.token_bytes(32)
def authorize(token, trusted_key):
    try:
        claims = jwt.decode(token, trusted_key, algorithms=["HS256"],
            issuer="demo-issuer", audience="orders",
            options={"require":["exp","iat","iss","aud","sub"]})
    except jwt.InvalidTokenError as exc:
        raise PermissionError("invalid credentials") from exc
    scope = claims.get("scope")
    if not isinstance(scope,str) or "orders:read" not in scope.split():
        raise PermissionError("insufficient permission")
    return claims["sub"]

now = int(time.time())
payload = {"sub":"alice","iss":"demo-issuer","aud":"orders","iat":now,
           "exp":now+60,"scope":"orders:read"}
token = jwt.encode(payload,key,algorithm="HS256")
print(authorize(token,key))
```

**Step-by-step explanation**

1. Generate a short-lived fixture
2. Validate signature, required claims, time, issuer and audience
3. Authorize exact scope membership

**Sample input**  
Demo subject alice with orders:read

**Sample output**

```text
alice
```

**Time complexity**  
`O(b) for b token bytes under this HMAC fixture`

**Space complexity**  
`O(b) decoded claims`

**Error handling**  
Invalid credentials fail authentication and missing scope fails authorization.

**Production improvements**  
Use an approved identity provider, managed key rotation, bounded token size and per-resource authorization.

## Reference documentation

- [Python](https://docs.python.org/3.14/library/index.html)
- [Asyncio](https://docs.python.org/3.14/library/asyncio-task.html)
- [FastAPI](https://fastapi.tiangolo.com/advanced/testing-websockets/)
- [Pydantic](https://docs.pydantic.dev/latest/concepts/validators/)
- [MCP](https://github.com/modelcontextprotocol/python-sdk)
- [OpenAI](https://developers.openai.com/api/docs/guides/text?lang=python)
- [Redis](https://redis.io/docs/latest/commands/xreadgroup/)
- [PyJWT](https://pyjwt.readthedocs.io/en/stable/api.html)
- [Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- [Chroma](https://docs.trychroma.com/docs/querying-collections/metadata-filtering)
