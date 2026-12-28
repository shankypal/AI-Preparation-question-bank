# Generative AI frameworks and libraries

41 tools · 287 answered questions · 41 Python examples · 8 comparison tables

Use the same number for a chapter and its Python file. For example, run python f02.py from framework_lab after installing langgraph. Read the Setup line under question 3 first. Package names are separated by dots (·). MODEL is specific to each example. Use a fresh environment for each stack and lock a compatible release after testing. Install only the packages you need. Keep credentials in environment variables and use test accounts with spending limits.

These are focused examples. Five ran locally, including a random tiny Transformers model, a LangSmith wrapper with export disabled and a Python provider without the Promptfoo CLI. All other scripts received syntax checks only. Hosted inference, training, telemetry export and database services may cost money or create records. Use approved test data. The Mastra example is a Python HTTP client for a TypeScript server. For Promptfoo, run promptfoo eval -c promptfooconfig.yaml in framework_lab with its CLI installed. AutoGen is included for legacy interviews.

For a 45-minute mock interview, spend 5 minutes clarifying the workload, 10 comparing two options, 15 adapting an example, 10 diagnosing a failure and 5 defining a rollback threshold. Score each area from 0 to 2. Award 2 for a specific implementation and verifiable evidence, 1 for a plausible explanation and 0 for a missing or unsafe decision.

## Maturity and adoption

Mature means an established operational pattern. Widely adopted marks a familiar ecosystem choice. Emerging marks tools or interfaces that merit extra compatibility testing. These overlapping categories use one editorial label per tool for interview planning. They are qualitative judgments without market-share estimates. Archived means the upstream project has stopped active maintenance. Experimental applies at feature level, including TRL’s experimental modules. Treat unrestricted generated-code execution as unsuitable for production and evaluate isolated executors separately. See [TRL experimental features](https://huggingface.co/docs/trl/main/en/experimental) and [AutoGen repository](https://github.com/microsoft/autogen).

## Comparison tables

### Agents and workflows

| Framework | Classification | Best fit | Benchmark | Trade-off |
|---|---|---|---|---|
| [LangChain](#f1) | Widely adopted | Tool-driven support | Model turns per resolution | For a single extraction call, a provider SDK has fewer moving parts. Pick LangGraph for explicit branching and durable approval states. |
| [LangGraph](#f2) | Widely adopted | Resumable workflows | Checkpoint cost | Use LangChain for a conventional tool loop. A graph adds state migration and checkpoint management to simple calls. |
| [CrewAI](#f5) | Widely adopted | Role-based reviews | Cost per approved draft | Prefer LangGraph when approvals and recovery must follow exact transitions. Natural-language role descriptions cannot enforce access. |
| [AutoGen](#f6) | Archived | Legacy conversations | Migration parity | Avoid new dependencies on an archived runtime. Evaluate Microsoft Agent Framework or LangGraph against saved transcripts. |
| [OpenAI Agents SDK](#f7) | Widely adopted | Specialist routing | Transfers per task | For strict deterministic branching choose LangGraph. Handoffs require deliberate filtering of conversation data. |
| [Pydantic AI](#f8) | Emerging | Typed Python services | Validation retries | Use Instructor for extraction without a tool loop. A schema can accept a plausible but false order status. |
| [Google ADK](#f9) | Emerging | Session-based workflows | Critical path time | Use a simple function for deterministic transformations. LangGraph provides more explicit graph-level state merging. |
| [Semantic Kernel](#f10) | Mature | Existing plugin estates | Schema failures | For new agent projects compare Microsoft Agent Framework. Maintaining plugin schemas and connector-specific behavior adds work to a single endpoint. |
| [Agno](#f12) | Emerging | Session-aware teams | History growth | Choose LangGraph for exact checkpoint transitions. Automatic history inclusion can silently increase prompt size. |
| [Mastra](#f13) | Emerging | TypeScript product teams | Cross-service latency | Pydantic AI is a better fit for Python-only deployments. A separate Node service adds a network boundary and deployment lifecycle. |
| [Strands Agents](#f14) | Emerging | Model-selected AWS tools | Throttle rate | Choose ADK workflows for predetermined stage order. A model-selected loop has variable cost and timing. |
| [smolagents](#f15) | Emerging | Action-format experiments | Operations per task | Prefer a fixed pipeline for predictable operations. Generated code execution is an experimental deployment pattern requiring strong isolation. |

### Retrieval pipelines

| Framework | Classification | Best fit | Benchmark | Trade-off |
|---|---|---|---|---|
| [LlamaIndex](#f3) | Widely adopted | Document ingestion and synthesis | Source recall | Choose Haystack when explicit component routing dominates. Default chunk boundaries can break tables and section references. |
| [Haystack](#f4) | Mature | Explicit retrieval pipelines | Recall by query type | Use LlamaIndex for quick document-to-query assembly. Explicit wiring needs maintenance when component schemas change. |

### Prompt programming and output control

| Framework | Classification | Best fit | Benchmark | Trade-off |
|---|---|---|---|---|
| [DSPy](#f11) | Emerging | Metric-driven prompt tuning | Held-out quality per dollar | With few trustworthy labels use hand-written templates and Promptfoo regression tests. A weak metric rewards shortcuts. |
| [Guidance](#f39) | Emerging | Inline constraints | Legal choice accuracy | Use Instructor for provider-hosted schema validation when logits are unavailable. Backend support varies and a forced choice can hide uncertainty. |
| [Instructor](#f40) | Widely adopted | Typed extraction | Verified fields per dollar | Use Outlines for local decoding constraints. Retries cost tokens and a valid object can contain invented values. |
| [Outlines](#f41) | Emerging | Schema-constrained decoding | Valid and correct outputs | Guidance is convenient for interleaving generated fields with program logic. Very complex schemas can be costly or unsupported. |

### Model engineering

| Framework | Classification | Best fit | Benchmark | Trade-off |
|---|---|---|---|---|
| [Hugging Face Transformers](#f16) | Widely adopted | Direct model control | Prefill and decode time | For shared high-concurrency inference evaluate vLLM. A bare generate call leaves scheduling and admission control to the application. |
| [PEFT](#f17) | Widely adopted | Small domain adapters | Trainable parameter count | Use full tuning if a measured quality gap persists with adequate data. PEFT still needs the base weights and activations. TRL can supply the training loop. |
| [TRL](#f18) | Widely adopted | Supervised or preference training | Supervised tokens per second | Choose RAG for frequently changing facts. Use PEFT inside TRL when parameter storage is the bottleneck. |

### Inference and routing

| Framework | Classification | Best fit | Benchmark | Trade-off |
|---|---|---|---|---|
| [vLLM](#f19) | Widely adopted | Concurrent GPU inference | Requests meeting latency targets | For a single CPU laptop consider llama.cpp. Large contexts can exhaust KV capacity even if weights fit. |
| [SGLang](#f20) | Emerging | Repeated prompt prefixes | Reused prefix tokens | Compare vLLM using the same model and traffic. Unique prefixes, cache eviction and replica routing can erase reuse gains. |
| [Ollama](#f21) | Widely adopted | Local model management | Cold-start duration | For high-throughput shared GPUs benchmark vLLM. Workstation memory and model switching can dominate latency. |
| [llama.cpp](#f22) | Mature | Edge inference | Peak resident memory | Ollama simplifies local model management. Manual build flags, templates and hardware tuning cost engineering time. |
| [LiteLLM](#f23) | Widely adopted | Provider gateway | Attempts per request | Use a native client for unique provider features. Common request fields do not ensure identical tool semantics, privacy or pricing. |

### Vector search

| Framework | Classification | Best fit | Benchmark | Trade-off |
|---|---|---|---|---|
| [Pinecone](#f24) | Widely adopted | Hosted vector search | Write visibility | Choose pgvector for transactional joins. Network calls, service charges and write visibility must be accounted for. |
| [ChromaDB](#f25) | Widely adopted | Local retrieval fixtures | Filtered IDs | For complex transactional updates prefer pgvector. A process-local test cannot demonstrate distributed durability. |
| [FAISS](#f26) | Mature | Exact retrieval baseline | Recall versus memory | Choose Qdrant for managed record updates and payload filters. FAISS alone leaves access control, ID mapping and recovery to the host. |
| [Qdrant](#f27) | Mature | Payload-filtered retrieval | Filtered recall | FAISS is simpler for immutable arrays. Payload indexing and distributed replicas add memory and operational cost. |
| [Weaviate](#f28) | Mature | Hybrid text search | Rank quality by intent | For SQL-heavy products choose pgvector. Hybrid scores depend on candidate sets and fusion settings, making global thresholds fragile. |
| [Milvus](#f29) | Mature | Large vector collections | Freshness under ingestion | Choose Chroma for a small local fixture. Distributed Milvus requires attention to segment lifecycle, consistency and resource scheduling. |
| [pgvector](#f30) | Widely adopted | Relational RAG | Query plan and recall | Consider Qdrant for independently scaled search. Index builds and vector scans compete with transactional traffic. |

### Tracing and lifecycle

| Framework | Classification | Best fit | Benchmark | Trade-off |
|---|---|---|---|---|
| [LangSmith](#f31) | Widely adopted | Trace-to-dataset review | Failures reproduced | Phoenix may fit an existing OpenTelemetry stack. Trace payload retention, redaction and sampling require explicit policy. |
| [Langfuse](#f32) | Widely adopted | Prompt release analysis | Version-specific error rate | Choose MLflow when model experiments and registry lineage dominate. Running the ingestion and storage stack yourself creates operational work. |
| [Arize Phoenix](#f33) | Mature | OpenTelemetry diagnostics | Complete trace rate | Choose LangSmith for a team centered on its existing datasets. Generic spans need semantic attributes to support specialized views. |
| [MLflow](#f37) | Mature | Experiment lineage | Reproducible releases | For prompt-centric reviewer workflows consider Langfuse. Logging a model alone leaves retrieval snapshots and prompt configuration untracked. |

### Evaluation and regression

| Framework | Classification | Best fit | Benchmark | Trade-off |
|---|---|---|---|---|
| [Ragas](#f34) | Widely adopted | Retrieval evaluation | Context precision | Choose Promptfoo for declarative provider comparisons. Judge-based scores depend on prompts, model behavior and reference quality. |
| [DeepEval](#f35) | Widely adopted | Python quality gates | False failure rate | Use ordinary assertions for exact invariants. Ragas is a useful alternative for retrieval-focused studies. Judge variance can make individual builds flaky. |
| [TruLens](#f36) | Mature | Component feedback | Feedback coverage | Consider DeepEval for test-case assertions alone. A changed span structure can invalidate feedback selectors. |
| [Promptfoo](#f38) | Widely adopted | Declarative test matrices | Regression cost | Use DSPy when the objective is automated program optimization. A broad prompt-by-provider matrix can multiply costs. |

<a id="f1"></a>

## 1. LangChain

Agents and workflows · Widely adopted · [Official reference](https://docs.langchain.com/oss/python/langchain/agents) · [Python file](framework_lab/f01.py)

### 1.1 · Purpose

**What problem would justify LangChain in a production architecture?**

An application framework for composing model interfaces, tools and middleware. Use it for a support assistant that can look up shipping status.

### 1.2 · Architecture

**How does LangChain execute work, and which components own it?**

create_agent builds a LangGraph runtime. The model node emits messages, the tool node executes requests and returns correlated results, and the model gets another turn until it stops or reaches a limit.

### 1.3 · Implementation

**How would you implement a minimal LangChain integration in Python?**

Key interfaces include create_agent, invoke, tool.

Setup · langchain · langchain-openai · OPENAI_API_KEY and MODEL

Syntax checked only. Exercise the integration in a test environment.

```python
import os
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_openai import ChatOpenAI

@tool
def status(order: str) -> str:
    """Read a demo order status."""
    return {"A": "shipped"}.get(order, "unknown")

app = create_agent(ChatOpenAI(model=os.environ["MODEL"]), tools=[status])
result = app.invoke({"messages": [{"role":"user","content":"Check order A"}]},
                    config={"recursion_limit": 8})
print(result["messages"][-1].content)
```

### 1.4 · Decision

**When would you choose LangChain, and when would you switch?**

The shared tool interface makes provider experiments cheap. For a single extraction call, a provider SDK has fewer moving parts. Pick LangGraph for explicit branching and durable approval states.

### 1.5 · Performance

**How would you benchmark and scale LangChain?**

Count model turns and tool latency separately. Bind tenant identity on the server and limit concurrent calls per provider across replicas.

### 1.6 · Debugging

**Why did switching models double tool calls?**

Compare translated schemas, tool descriptions and stop reasons on recorded inputs. Enforce a turn budget and deduplicate effects by business operation, since a new call ID may represent the same intent.

### 1.7 · Advanced follow-up

**How would you enforce a per-request tool budget across parallel calls?**

Reserve units atomically before dispatch in middleware or a shared tool wrapper. Reject excess calls with a structured result. A graph recursion limit bounds steps but several tools can run in one step.

<a id="f2"></a>

## 2. LangGraph

Agents and workflows · Widely adopted · [Official reference](https://docs.langchain.com/oss/python/langgraph/graph-api) · [Python file](framework_lab/f02.py)

### 2.1 · Purpose

**What problem would justify LangGraph in a production architecture?**

A stateful graph runtime for workflows that pause, branch or recover. A refund review can wait for approval across requests.

### 2.2 · Architecture

**How does LangGraph execute work, and which components own it?**

StateGraph declares shared fields, nodes and edges. compile builds an executable graph. Each step reads a snapshot and merges updates through reducers. A checkpointer saves progress under a thread ID.

### 2.3 · Implementation

**How would you implement a minimal LangGraph integration in Python?**

Key interfaces include StateGraph, compile, invoke, InMemorySaver.

Setup · langgraph · local

Local run · True

```python
from typing import TypedDict
from langgraph.graph import START, END, StateGraph
from langgraph.checkpoint.memory import InMemorySaver

class State(TypedDict):
    amount: int
    review: bool

g = StateGraph(State)
g.add_node("check", lambda s: {"review": s["amount"] > 500})
g.add_edge(START, "check")
g.add_edge("check", END)
app = g.compile(checkpointer=InMemorySaver())
print(app.invoke({"amount": 600, "review": False},
                 {"configurable": {"thread_id":"demo"}})["review"])
```

### 2.4 · Decision

**When would you choose LangGraph, and when would you switch?**

Explicit transitions make recovery and replay testable. Use LangChain for a conventional tool loop. A graph adds state migration and checkpoint management to simple calls.

### 2.5 · Performance

**How would you benchmark and scale LangGraph?**

Measure checkpoint bytes and step duration. Use a durable saver across replicas and serialize conflicting runs on a thread.

### 2.6 · Debugging

**Why did resuming approval repeat a payment?**

An interrupted node starts again. Move the effect behind approval and record its operation ID in a durable ledger. Reconcile uncertain provider outcomes before retry.

### 2.7 · Advanced follow-up

**Two branches update the same list. How do you prevent lost results?**

Declare a reducer for that state key and return only new entries from each node. For replay safety, merge by stable evidence ID and sort before presenting results. Test both completion orders.

<a id="f3"></a>

## 3. LlamaIndex

Retrieval pipelines · Widely adopted · [Official reference](https://developers.llamaindex.ai/python/framework/module_guides/indexing/vector_store_index/) · [Python file](framework_lab/f03.py)

### 3.1 · Purpose

**What problem would justify LlamaIndex in a production architecture?**

A data framework that connects private documents to retrieval and response synthesis. Use it for policy search with citations.

### 3.2 · Architecture

**How does LlamaIndex execute work, and which components own it?**

Readers produce documents. Transformations split them into nodes with metadata. VectorStoreIndex embeds nodes and a retriever embeds the question to find neighbors. A query engine can synthesize an answer separately.

### 3.3 · Implementation

**How would you implement a minimal LlamaIndex integration in Python?**

Key interfaces include VectorStoreIndex.from_documents, as_retriever, retrieve.

Setup · llama-index-core · llama-index-embeddings-openai · OPENAI_API_KEY

Syntax checked only. Exercise the integration in a test environment.

```python
from llama_index.core import Document, VectorStoreIndex
from llama_index.embeddings.openai import OpenAIEmbedding

index = VectorStoreIndex.from_documents(
    [Document(text="Returns accepted for 30 days.", metadata={"page":2})],
    embed_model=OpenAIEmbedding())
for hit in index.as_retriever(similarity_top_k=1).retrieve("Return window?"):
    print(hit.node.metadata, hit.node.get_content())
```

### 3.4 · Decision

**When would you choose LlamaIndex, and when would you switch?**

Node metadata preserves evidence for inspection. Choose Haystack when explicit component routing dominates. Default chunk boundaries can break tables and section references.

### 3.5 · Performance

**How would you benchmark and scale LlamaIndex?**

Batch embedding writes, persist the index externally and track recall by document type. Version the splitter and embedding model together.

### 3.6 · Debugging

**Why are citations pointing to obsolete clauses?**

Inspect retrieved node IDs before generation. Delete removed nodes by source revision and switch readers to a validated index snapshot after reingestion.

### 3.7 · Advanced follow-up

**How do you isolate retrieval from synthesis errors?**

Call the retriever directly on labeled queries. Record source IDs and recall at k, then feed gold passages to the same synthesizer. If the oracle run fails, inspect the prompt and answer grounding.

<a id="f4"></a>

## 4. Haystack

Retrieval pipelines · Mature · [Official reference](https://docs.haystack.deepset.ai/docs/inmemorybm25retriever) · [Python file](framework_lab/f04.py)

### 4.1 · Purpose

**What problem would justify Haystack in a production architecture?**

A component pipeline framework for search and generation. Use a lexical baseline when product identifiers must match.

### 4.2 · Architecture

**How does Haystack execute work, and which components own it?**

Pipeline connects named component inputs and outputs. A document store holds content and the BM25 retriever ranks by term frequency, rarity and length normalization. A downstream ranker can refine candidates.

### 4.3 · Implementation

**How would you implement a minimal Haystack integration in Python?**

Key interfaces include Pipeline.add_component, run, InMemoryBM25Retriever.

Setup · haystack-ai · local

Syntax checked only. Exercise the integration in a test environment.

```python
from haystack import Document, Pipeline
from haystack.document_stores.in_memory import InMemoryDocumentStore
from haystack.components.retrievers.in_memory import InMemoryBM25Retriever

store = InMemoryDocumentStore()
store.write_documents([Document(content="Refund policy"), Document(content="Delivery times")])
pipe = Pipeline()
pipe.add_component("search", InMemoryBM25Retriever(document_store=store))
print(pipe.run({"search":{"query":"refund","top_k":1}})["search"]["documents"][0].content)
```

### 4.4 · Decision

**When would you choose Haystack, and when would you switch?**

Named sockets expose intermediate results for tests. Use LlamaIndex for quick document-to-query assembly. Explicit wiring needs maintenance when component schemas change.

### 4.5 · Performance

**How would you benchmark and scale Haystack?**

Benchmark recall at a fixed candidate count. Replace the in-memory store with an indexed service for large corpora and scale rerankers separately.

### 4.6 · Debugging

**Why does the SKU search miss AB-12?**

Inspect query and document tokens for punctuation splitting. Add a normalized exact-match field and fuse its results before semantic reranking.

### 4.7 · Advanced follow-up

**How would you introduce dense retrieval without breaking exact matches?**

Keep the BM25 branch, add a dense retriever and join by document ID. Start with reciprocal rank fusion using the sum of 1/(60 + rank) across lists. Compare per-slice recall with the lexical baseline.

<a id="f5"></a>

## 5. CrewAI

Agents and workflows · Widely adopted · [Official reference](https://docs.crewai.com/en/concepts/crews) · [Python file](framework_lab/f05.py)

### 5.1 · Purpose

**What problem would justify CrewAI in a production architecture?**

A role-based orchestration framework for teams that produce and review artifacts, such as a research brief.

### 5.2 · Architecture

**How does CrewAI execute work, and which components own it?**

Agents own roles and tools. Tasks declare expected results and context. Crew.kickoff schedules tasks by process and supplies earlier results to dependent agents. Hierarchical execution adds manager decisions.

### 5.3 · Implementation

**How would you implement a minimal CrewAI integration in Python?**

Key interfaces include Agent, Task, Crew.kickoff.

Setup · crewai · OPENAI_API_KEY and MODEL using a supported provider identifier

Syntax checked only. Exercise the integration in a test environment.

```python
import os
from crewai import Agent, Crew, Process, Task

def worker(role):
    return Agent(role=role, goal="Preserve exact policy terms",
                 backstory="You audit store policies.", llm=os.environ["MODEL"],
                 allow_delegation=False, max_iter=3)

a, b = worker("Writer"), worker("Reviewer")
draft = Task(description="Summarize: Returns within 30 days.", agent=a,
             expected_output="One sentence")
audit = Task(description="Compare draft with the original: Returns within 30 days.",
             expected_output="Verdict with evidence", agent=b, context=[draft])
print(Crew(agents=[a,b], tasks=[draft,audit], process=Process.sequential).kickoff().raw)
```

### 5.4 · Decision

**When would you choose CrewAI, and when would you switch?**

Task ownership is easy to explain to business reviewers. Prefer LangGraph when approvals and recovery must follow exact transitions. Natural-language role descriptions cannot enforce access.

### 5.5 · Performance

**How would you benchmark and scale CrewAI?**

Track tokens by task and retries per crew. Parallelize independent briefs in bounded workers and cap delegation.

### 5.6 · Debugging

**How can a reviewer miss a fabricated source?**

The reviewer may only see the draft. Pass original evidence IDs, validate them against a trusted store and escalate unsupported claims.

### 5.7 · Advanced follow-up

**Would you use a manager for two tasks with a fixed dependency?**

I would start sequentially and pass the first result as explicit context. Pay for a manager only if dynamic allocation improves completion on a representative set after counting extra requests.

<a id="f6"></a>

## 6. AutoGen

Agents and workflows · Archived · [Official reference](https://github.com/microsoft/autogen) · [Python file](framework_lab/f06.py)

### 6.1 · Purpose

**What problem would justify AutoGen in a production architecture?**

A historical Microsoft framework for conversational teams. Maintain existing review bots while planning migration. The upstream repository is archived.

### 6.2 · Architecture

**How does AutoGen execute work, and which components own it?**

AgentChat teams schedule participants on a message runtime. RoundRobinGroupChat rotates speakers, distributes messages and checks termination conditions. Client objects own model connections.

### 6.3 · Implementation

**How would you implement a minimal AutoGen integration in Python?**

Key interfaces include RoundRobinGroupChat, MaxMessageTermination, run.

Setup · autogen-agentchat · autogen-ext[openai] · legacy 0.7 line · OPENAI_API_KEY and supported MODEL

Syntax checked only. Exercise the integration in a test environment.

```python
import asyncio, os
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.conditions import MaxMessageTermination
from autogen_ext.models.openai import OpenAIChatCompletionClient

async def main():
    client = OpenAIChatCompletionClient(model=os.environ["MODEL"])
    try:
        team = RoundRobinGroupChat([
            AssistantAgent("writer", model_client=client),
            AssistantAgent("critic", model_client=client, system_message="Check factual accuracy.")
        ], termination_condition=MaxMessageTermination(3))
        print((await team.run(task="Summarize: window is 30 days")).stop_reason)
    finally:
        await client.close()

if __name__ == "__main__":
    asyncio.run(main())
```

### 6.4 · Decision

**When would you choose AutoGen, and when would you switch?**

Explicit speaker order helps reproduce existing conversations. Avoid new dependencies on an archived runtime. Evaluate Microsoft Agent Framework or LangGraph against saved transcripts.

### 6.5 · Performance

**How would you benchmark and scale AutoGen?**

Repeated history raises token cost. Limit turns, isolate each conversation and drain old workers during migration.

### 6.6 · Debugging

**What should a migration parity test assert?**

Compare allowed tool actions, terminal states, total turns and costs on fixed cases. Exact generated prose is too brittle for a release gate.

### 6.7 · Advanced follow-up

**Does a limit of three messages guarantee three model calls?**

No. A user task can count toward the message limit and a participant can issue additional internal calls. Capture model-client usage and enforce independent time and spend limits.

<a id="f7"></a>

## 7. OpenAI Agents SDK

Agents and workflows · Widely adopted · [Official reference](https://openai.github.io/openai-agents-python/running_agents/) · [Python file](framework_lab/f07.py)

### 7.1 · Purpose

**What problem would justify OpenAI Agents SDK in a production architecture?**

A Python SDK for tool loops, handoffs, guardrails and tracing. Use it to route support conversations to specialists.

### 7.2 · Architecture

**How does OpenAI Agents SDK execute work, and which components own it?**

Runner maintains the active Agent and items. Model output can request a function, transfer control or finish. A handoff changes the active agent. An agent exposed as a tool returns control to the caller.

### 7.3 · Implementation

**How would you implement a minimal OpenAI Agents SDK integration in Python?**

Key interfaces include Agent, function_tool, Runner.run_sync.

Setup · openai-agents · OPENAI_API_KEY and MODEL

Syntax checked only. Exercise the integration in a test environment.

```python
import os
from agents import Agent, Runner, function_tool

@function_tool
def return_days() -> int:
    """Get the public return window."""
    return 30

specialist = Agent(name="Returns", model=os.environ["MODEL"],
                   instructions="Use return_days.", tools=[return_days])
root = Agent(name="FrontDesk", model=os.environ["MODEL"],
             instructions="Transfer returns questions.", handoffs=[specialist])
print(Runner.run_sync(root, "How long for returns?", max_turns=5).final_output)
```

### 7.4 · Decision

**When would you choose OpenAI Agents SDK, and when would you switch?**

The SDK handles turn bookkeeping and records execution spans. For strict deterministic branching choose LangGraph. Handoffs require deliberate filtering of conversation data.

### 7.5 · Performance

**How would you benchmark and scale OpenAI Agents SDK?**

Measure time per handoff and tool. Bound turns and wall time independently and keep session data in shared storage for horizontal scaling.

### 7.6 · Debugging

**How do you stop a specialist seeing private notes?**

Filter the transferred history, build a minimal approved summary and enforce scope inside each function. Inspect traces for sensitive fields too.

### 7.7 · Advanced follow-up

**Should a refund specialist be a tool or a handoff?**

Use a tool if the front desk must combine multiple findings and own the answer. Transfer control when the specialist needs a continuing conversation. Reauthorize writes in either path.

<a id="f8"></a>

## 8. Pydantic AI

Agents and workflows · Emerging · [Official reference](https://ai.pydantic.dev/agents/) · [Python file](framework_lab/f08.py)

### 8.1 · Purpose

**What problem would justify Pydantic AI in a production architecture?**

A typed agent framework for Python services that need validated decisions and scoped dependencies.

### 8.2 · Architecture

**How does Pydantic AI execute work, and which components own it?**

Agent derives a schema from output_type. RunContext carries dependencies to tools. The runtime validates model output and can request correction within a retry limit.

### 8.3 · Implementation

**How would you implement a minimal Pydantic AI integration in Python?**

Key interfaces include Agent.tool, RunContext, run_sync.

Setup · pydantic-ai · OPENAI_API_KEY and MODEL with an openai: prefix

Syntax checked only. Exercise the integration in a test environment.

```python
import os
from typing import Literal
from pydantic import BaseModel
from pydantic_ai import Agent, RunContext

class Finding(BaseModel):
    status: Literal["sent","unknown"]

agent = Agent(os.environ["MODEL"], deps_type=dict, output_type=Finding, retries=1)

@agent.tool
def lookup(ctx: RunContext[dict], order: str) -> str:
    """Read an order in this request's scope."""
    return ctx.deps.get(order, "unknown")

print(agent.run_sync("Look up A", deps={"A":"sent"}).output)
```

### 8.4 · Decision

**When would you choose Pydantic AI, and when would you switch?**

Type checks and validation integrate naturally with Python domain models. Use Instructor for extraction without a tool loop. A schema can accept a plausible but false order status.

### 8.5 · Performance

**How would you benchmark and scale Pydantic AI?**

Track correction attempts and tokens per accepted result. Reuse async provider pools and pass separate dependencies per request.

### 8.6 · Debugging

**A valid answer names another tenant’s order. What failed?**

Structural validation succeeded. Bind retrieval to authenticated dependencies and check returned identifiers against the request before exposing data.

### 8.7 · Advanced follow-up

**How do you test dependency isolation without calling a model?**

Extract the scoped lookup into a pure function and pass two fake repositories that share an order ID. Then run an agent integration test with a test model and assert only the supplied dependency was queried.

<a id="f9"></a>

## 9. Google ADK

Agents and workflows · Emerging · [Official reference](https://google.github.io/adk-docs/agents/workflow-agents/sequential-agents/) · [Python file](framework_lab/f09.py)

### 9.1 · Purpose

**What problem would justify Google ADK in a production architecture?**

An agent development kit combining model-driven agents with explicit workflows. Use it for a draft followed by a compliance check.

### 9.2 · Architecture

**How does Google ADK execute work, and which components own it?**

SequentialAgent invokes children in order. LlmAgent writes its output_key into session state. A Runner streams events and a session service persists changes between calls.

### 9.3 · Implementation

**How would you implement a minimal Google ADK integration in Python?**

Key interfaces include LlmAgent, SequentialAgent, ParallelAgent.

Setup · google-adk · MODEL set to an ADK-compatible model · builds the workflow only

Syntax checked only. Exercise the integration in a test environment.

```python
import os
from google.adk.agents import LlmAgent, SequentialAgent

model = os.environ["MODEL"]
draft = LlmAgent(name="Draft", model=model, instruction="Summarize the request.",
                 output_key="draft")
review = LlmAgent(name="Review", model=model, instruction="Review this draft: {draft}")
root_agent = SequentialAgent(name="Editorial", sub_agents=[draft, review])
print([a.name for a in root_agent.sub_agents])
```

### 9.4 · Decision

**When would you choose Google ADK, and when would you switch?**

Fixed sequencing separates process control from language generation. Use a simple function for deterministic transformations. LangGraph provides more explicit graph-level state merging.

### 9.5 · Performance

**How would you benchmark and scale Google ADK?**

Measure summed stage latency. Parallelize independent checks with unique output keys and persist session state outside workers.

### 9.6 · Debugging

**Why does a reviewer see an earlier draft?**

Inspect session reuse and output keys after a failed stage. Scope drafts by run ID and require a successful current-stage event before review.

### 9.7 · Advanced follow-up

**How would you parallelize a three-stage policy review?**

Run independent checks under ParallelAgent with distinct output keys, followed by a sequential aggregator. With 2 s and 3 s checks plus a 1 s merge, the ideal path falls from 6 s to 4 s before overhead.

<a id="f10"></a>

## 10. Semantic Kernel

Agents and workflows · Mature · [Official reference](https://learn.microsoft.com/en-us/semantic-kernel/concepts/plugins/adding-native-plugins) · [Python file](framework_lab/f10.py)

### 10.1 · Purpose

**What problem would justify Semantic Kernel in a production architecture?**

An SDK for connecting typed enterprise functions to model services. Useful in an existing Microsoft application with domain plugins.

### 10.2 · Architecture

**How does Semantic Kernel execute work, and which components own it?**

A Kernel holds services and plugins. Decorated functions contribute names, descriptions and parameters. A connector can advertise those functions to a model or the host can invoke one directly.

### 10.3 · Implementation

**How would you implement a minimal Semantic Kernel integration in Python?**

Key interfaces include Kernel.add_plugin, kernel_function, Kernel.invoke.

Setup · semantic-kernel · native plugin, no model

Syntax checked only. Exercise the integration in a test environment.

```python
import asyncio
from semantic_kernel import Kernel
from semantic_kernel.functions import kernel_function

class Policy:
    @kernel_function(description="Get the return period in days")
    def days(self) -> int:
        return 30

async def main():
    kernel = Kernel()
    kernel.add_plugin(Policy(), plugin_name="policy")
    result = await kernel.invoke(plugin_name="policy", function_name="days")
    print(result.value)

asyncio.run(main())
```

### 10.4 · Decision

**When would you choose Semantic Kernel, and when would you switch?**

Native business rules remain independently callable and testable. For new agent projects compare Microsoft Agent Framework. Maintaining plugin schemas and connector-specific behavior adds work to a single endpoint.

### 10.5 · Performance

**How would you benchmark and scale Semantic Kernel?**

Expose a narrow plugin subset to reduce prompt tokens. Pool service clients and keep user context request-local.

### 10.6 · Debugging

**Why does a tool work directly but fail through the model?**

Inspect the advertised parameter schema, connector function settings and serialized arguments. Add a contract test that invokes the same plugin both ways.

### 10.7 · Advanced follow-up

**How do you roll out a renamed plugin argument?**

Introduce a versioned function, keep the old signature during migration and compare tool selection and rejection rates. Retire the old version after traces show no callers depend on it.

<a id="f11"></a>

## 11. DSPy

Prompt programming and output control · Emerging · [Official reference](https://dspy.ai/learn/programming/modules/) · [Python file](framework_lab/f11.py)

### 11.1 · Purpose

**What problem would justify DSPy in a production architecture?**

A programming and optimization library for language model pipelines. Use it when a measured classifier must improve over repeated prompt edits.

### 11.2 · Architecture

**How does DSPy execute work, and which components own it?**

A signature defines inputs and outputs. Predict renders it via an adapter and parses an LM response. An optimizer evaluates candidate instructions or demonstrations against a metric and returns a compiled program.

### 11.3 · Implementation

**How would you implement a minimal DSPy integration in Python?**

Key interfaces include Predict, BootstrapFewShot.compile, configure.

Setup · dspy · MODEL with provider prefix and provider credentials

Syntax checked only. Exercise the integration in a test environment.

```python
import os, dspy
dspy.configure(lm=dspy.LM(os.environ["MODEL"]))
examples = [dspy.Example(ticket=t, label=y).with_inputs("ticket")
            for t,y in [("Cannot sign in","login"), ("Charged twice","billing")]]
def score(example, pred, trace=None):
    return pred.label.strip().lower() == example.label
opt = dspy.BootstrapFewShot(metric=score, max_bootstrapped_demos=1, max_labeled_demos=1)
program = opt.compile(dspy.Predict("ticket -> label"), trainset=examples)
print(program(ticket="Duplicate charge").label)
```

### 11.4 · Decision

**When would you choose DSPy, and when would you switch?**

You can reproduce optimization from datasets, metrics and saved artifacts. With few trustworthy labels use hand-written templates and Promptfoo regression tests. A weak metric rewards shortcuts.

### 11.5 · Performance

**How would you benchmark and scale DSPy?**

Budget compilation calls separately from serving. Cache compiled artifacts, bound example length and distribute held-out evaluations under quotas.

### 11.6 · Debugging

**Why did compilation improve dev scores but hurt real tickets?**

Check duplicate tickets and label imbalance. Split by customer and time, compare per-class recall and retest the frozen program on untouched traffic.

### 11.7 · Advanced follow-up

**When is a compiled prompt economically worthwhile?**

If compilation costs $60 and saves $0.003 per accepted result, break-even is 20,000 accepted results at unchanged quality. Include recompile frequency and the extra tokens from demonstrations.

<a id="f12"></a>

## 12. Agno

Agents and workflows · Emerging · [Official reference](https://docs.agno.com/agents/overview) · [Python file](framework_lab/f12.py)

### 12.1 · Purpose

**What problem would justify Agno in a production architecture?**

An agent and team framework for applications combining models, tools, session history and knowledge. Useful for a product support team with specialist tools.

### 12.2 · Architecture

**How does Agno execute work, and which components own it?**

Agent.run drives a model and tool loop. A Team can delegate to members. Configured storage loads session history while a knowledge store retrieves external evidence.

### 12.3 · Implementation

**How would you implement a minimal Agno integration in Python?**

Key interfaces include Agent.run, Team, tools.

Setup · agno · openai · OPENAI_API_KEY and MODEL

Syntax checked only. Exercise the integration in a test environment.

```python
import os
from agno.agent import Agent
from agno.models.openai import OpenAIChat

def warranty(product: str) -> str:
    """Look up public warranty information."""
    return {"A":"12 months"}.get(product, "unknown")

agent = Agent(model=OpenAIChat(id=os.environ["MODEL"]), tools=[warranty])
print(agent.run("Check warranty for A").content)
```

### 12.4 · Decision

**When would you choose Agno, and when would you switch?**

A small amount of configuration connects tools and reusable agents. Choose LangGraph for exact checkpoint transitions. Automatic history inclusion can silently increase prompt size.

### 12.5 · Performance

**How would you benchmark and scale Agno?**

Track history tokens and storage latency. Share a persistent database across replicas and enforce scoped session identifiers.

### 12.6 · Debugging

**How would you investigate answers leaking between sessions?**

Check user-to-session binding, retrieval filters and shared objects. Test identical questions with distinct private facts in two accounts.

### 12.7 · Advanced follow-up

**How do you prevent team members from flooding the leader with context?**

Have each member return a bounded finding and evidence IDs. Fetch details on demand and track both member and leader prompt tokens. Avoid carrying every raw tool result into the next turn.

<a id="f13"></a>

## 13. Mastra

Agents and workflows · Emerging · [Official reference](https://mastra.ai/reference/client-js/agents) · [Python file](framework_lab/f13.py)

### 13.1 · Purpose

**What problem would justify Mastra in a production architecture?**

A TypeScript framework for agents, tools and workflows. Choose it for a Node application sharing typed tools with a web product.

### 13.2 · Architecture

**How does Mastra execute work, and which components own it?**

The server registers agents under IDs. A client sends messages, the agent runs its model and tools, and a generate endpoint returns a result. The Python example consumes the HTTP boundary.

### 13.3 · Implementation

**How would you implement a minimal Mastra integration in Python?**

Key interfaces include Agent.generate, POST /api/agents/{id}/generate.

Setup · httpx · running Mastra server with a registered support agent and the shown JSON route · local demo

Syntax checked only. Exercise the integration in a test environment.

```python
import httpx
with httpx.Client(base_url="http://localhost:4111", timeout=30) as client:
    r = client.post("/api/agents/support/generate",
                    json={"messages":[{"role":"user","content":"Return window?"}]})
    r.raise_for_status()
    print(r.json()["text"])
```

### 13.4 · Decision

**When would you choose Mastra, and when would you switch?**

A shared TypeScript stack simplifies domain contracts for web teams. Pydantic AI is a better fit for Python-only deployments. A separate Node service adds a network boundary and deployment lifecycle.

### 13.5 · Performance

**How would you benchmark and scale Mastra?**

Measure first event and completion separately. Scale stateless handlers behind a gateway with external thread storage.

### 13.6 · Debugging

**The browser disconnects halfway through. Should the API retry?**

Check whether cancellation reached the provider and whether a tool committed. Use a durable run ID to fetch pending results before resubmitting.

### 13.7 · Advanced follow-up

**Where should workflow state live when Python calls a Node agent?**

Let one service own the run and durable state. Return a correlation ID to Python and persist client-side business status separately. Contract-test error codes and message envelopes across deployments.

<a id="f14"></a>

## 14. Strands Agents

Agents and workflows · Emerging · [Official reference](https://strandsagents.com/latest/documentation/docs/user-guide/quickstart/python/) · [Python file](framework_lab/f14.py)

### 14.1 · Purpose

**What problem would justify Strands Agents in a production architecture?**

A model-driven toolkit for building agents with Python functions and model providers. Useful for a Bedrock-based service with scoped lookups.

### 14.2 · Architecture

**How does Strands Agents execute work, and which components own it?**

The tool decorator derives a schema. Agent sends messages and schemas to its model, dispatches requested tools and appends results until the model finishes or execution is stopped.

### 14.3 · Implementation

**How would you implement a minimal Strands Agents integration in Python?**

Key interfaces include Agent, tool, BedrockModel.

Setup · strands-agents · configured AWS credentials, region and BEDROCK_MODEL_ID

Syntax checked only. Exercise the integration in a test environment.

```python
import os
from strands import Agent, tool
from strands.models import BedrockModel

@tool
def region_for(site: str) -> str:
    """Look up a public site region."""
    return {"HQ":"west"}.get(site, "unknown")

agent = Agent(model=BedrockModel(model_id=os.environ["BEDROCK_MODEL_ID"]),
              tools=[region_for])
print(agent("Which region contains HQ?"))
```

### 14.4 · Decision

**When would you choose Strands Agents, and when would you switch?**

Simple Python functions can be exercised outside the agent. Choose ADK workflows for predetermined stage order. A model-selected loop has variable cost and timing.

### 14.5 · Performance

**How would you benchmark and scale Strands Agents?**

Measure tool fan-out and provider throttling. Bound concurrent runs per account and apply deadlines at the service boundary.

### 14.6 · Debugging

**How do you keep a read-only agent read-only?**

Give the process a read-only identity and expose only approved queries. Inspect tool events and test denial using a sandbox identity.

### 14.7 · Advanced follow-up

**How do you distinguish an unavailable tool from an empty result?**

Return typed statuses for success, no match and temporary failure. Retry only transient safe reads with jitter. Verify the final response reports uncertainty if the lookup remains unavailable.

<a id="f15"></a>

## 15. smolagents

Agents and workflows · Emerging · [Official reference](https://huggingface.co/docs/smolagents/en/guided_tour) · [Python file](framework_lab/f15.py)

### 15.1 · Purpose

**What problem would justify smolagents in a production architecture?**

A compact Hugging Face library for tool-calling and code-based agents. Useful for bounded experiments comparing action formats.

### 15.2 · Architecture

**How does smolagents execute work, and which components own it?**

ToolCallingAgent parses structured requests, invokes registered tools and records observations. CodeAgent can compose operations in generated Python using an executor. Both iterate within a step budget.

### 15.3 · Implementation

**How would you implement a minimal smolagents integration in Python?**

Key interfaces include ToolCallingAgent.run, CodeAgent, tool.

Setup · smolagents · HF_TOKEN and a tool-capable HF_MODEL

Syntax checked only. Exercise the integration in a test environment.

```python
import os
from smolagents import InferenceClientModel, ToolCallingAgent, tool

@tool
def lookup(code: str) -> str:
    """Find a public product.
    Args:
        code: Catalog identifier.
    """
    return {"A":"Cable"}.get(code, "unknown")

model = InferenceClientModel(model_id=os.environ["HF_MODEL"])
print(ToolCallingAgent(model=model, tools=[lookup], max_steps=3).run("Look up A"))
```

### 15.4 · Decision

**When would you choose smolagents, and when would you switch?**

The execution format is easy to inspect during experiments. Prefer a fixed pipeline for predictable operations. Generated code execution is an experimental deployment pattern requiring strong isolation.

### 15.5 · Performance

**How would you benchmark and scale smolagents?**

Compare steps, executor startup and total tokens. Isolate workers with resource limits, restricted network access and no ambient credentials.

### 15.6 · Debugging

**Why did a shorter agent trace take longer?**

A single generated action may perform many operations. Measure executor time and tool counts inside each step before increasing parallelism.

### 15.7 · Advanced follow-up

**How would you compare code actions against JSON tool calls fairly?**

Hold the model, task set, tools and wall-clock budget fixed. Measure successful tasks, actual operations, denied operations and executor overhead. Reject any design that breaks isolation even if it solves more cases.

<a id="f16"></a>

## 16. Hugging Face Transformers

Model engineering · Widely adopted · [Official reference](https://huggingface.co/docs/transformers/en/main_classes/text_generation) · [Python file](framework_lab/f16.py)

### 16.1 · Purpose

**What problem would justify Hugging Face Transformers in a production architecture?**

A model library for loading architectures, tokenizers and pretrained weights. Use it for direct control of generation or training experiments.

### 16.2 · Architecture

**How does Hugging Face Transformers execute work, and which components own it?**

Auto classes select a model from configuration. A causal LM computes logits for the next token. generate selects tokens, extends the sequence and usually reuses cached attention keys and values.

### 16.3 · Implementation

**How would you implement a minimal Hugging Face Transformers integration in Python?**

Key interfaces include from_pretrained, generate, GenerationConfig.

Setup · transformers · torch · random tiny model, local

Local run · [[6, 29]] on the test installation

```python
import torch
from transformers import GPT2Config, GPT2LMHeadModel

torch.manual_seed(7)
cfg = GPT2Config(vocab_size=32, n_layer=1, n_head=2, n_embd=16,
                 n_positions=16, bos_token_id=1, eos_token_id=2, pad_token_id=0)
model = GPT2LMHeadModel(cfg).eval()
ids = torch.tensor([[1, 5, 6]])
with torch.inference_mode():
    out = model.generate(ids, attention_mask=torch.ones_like(ids),
                         max_new_tokens=2, do_sample=False)
print(out[:, ids.shape[1]:].tolist())
```

### 16.4 · Decision

**When would you choose Hugging Face Transformers, and when would you switch?**

Direct tensor access makes numerical debugging possible. For shared high-concurrency inference evaluate vLLM. A bare generate call leaves scheduling and admission control to the application.

### 16.5 · Performance

**How would you benchmark and scale Hugging Face Transformers?**

Measure prefill time and decode tokens per second separately. Bucket similar lengths and size batches against peak cache memory.

### 16.6 · Debugging

**Why does a batched decoder differ from single prompts?**

Verify padding side, attention masks, chat templates and sampling. For decoder-only batched generation test left padding and compare the first new token at equal settings.

### 16.7 · Advanced follow-up

**Estimate KV cache for 32 layers, 8 KV heads, head width 128, 4,096 tokens and two-byte values.**

Keys and values require 2 × 32 × 8 × 128 × 4,096 × 2 bytes, or 512 MiB per sequence. This excludes weights, workspaces, padding and allocator overhead.

<a id="f17"></a>

## 17. PEFT

Model engineering · Widely adopted · [Official reference](https://huggingface.co/docs/peft/en/quicktour) · [Python file](framework_lab/f17.py)

### 17.1 · Purpose

**What problem would justify PEFT in a production architecture?**

A library for parameter-efficient adaptation. Use it to maintain small domain adapters on a common base model.

### 17.2 · Architecture

**How does PEFT execute work, and which components own it?**

LoRA freezes a base weight and learns a scaled low-rank update BA. get_peft_model wraps chosen layers. The adapter stores factor weights and configuration linked to the base.

### 17.3 · Implementation

**How would you implement a minimal PEFT integration in Python?**

Key interfaces include LoraConfig, get_peft_model, save_pretrained.

Setup · peft · transformers · torch · local demonstration

Syntax checked only. Exercise the integration in a test environment.

```python
from transformers import LlamaConfig, LlamaForCausalLM
from peft import LoraConfig, get_peft_model

base = LlamaForCausalLM(LlamaConfig(vocab_size=64, hidden_size=32,
    intermediate_size=64, num_hidden_layers=1, num_attention_heads=4,
    num_key_value_heads=4))
cfg = LoraConfig(r=4, lora_alpha=8, target_modules=["q_proj","v_proj"],
                 task_type="CAUSAL_LM")
model = get_peft_model(base, cfg)
model.print_trainable_parameters()
assert any("lora_" in n and p.requires_grad for n,p in model.named_parameters())
```

### 17.4 · Decision

**When would you choose PEFT, and when would you switch?**

Fewer trainable parameters reduce gradient and optimizer storage. Use full tuning if a measured quality gap persists with adequate data. PEFT still needs the base weights and activations. TRL can supply the training loop.

### 17.5 · Performance

**How would you benchmark and scale PEFT?**

Measure trainable counts and activation peaks. Cache popular adapters per replica and pin their base revisions. Merge only after numerical and compatibility checks.

### 17.6 · Debugging

**The training loss is flat. Which tensors do you inspect?**

Print matched module names, requires_grad flags and gradients after backward. Check label masks and that the optimizer owns adapter parameters.

### 17.7 · Advanced follow-up

**How many LoRA parameters does one 4096 by 4096 projection add at rank 8?**

The two factors add 8 × (4096 + 4096) = 65,536 parameters without biases. That is about 0.39% of the original matrix. Multiply by adapted projections and layers for a full estimate.

<a id="f18"></a>

## 18. TRL

Model engineering · Widely adopted · [Official reference](https://huggingface.co/docs/trl/en/sft_trainer) · [Python file](framework_lab/f18.py)

### 18.1 · Purpose

**What problem would justify TRL in a production architecture?**

A training library for supervised and preference-based adaptation. Use SFT for stable output conventions and DPO for curated preference pairs.

### 18.2 · Architecture

**How does TRL execute work, and which components own it?**

SFTTrainer prepares examples and labels, computes token cross-entropy and updates weights through a Trainer loop. DPOTrainer instead uses chosen and rejected responses with a reference objective.

### 18.3 · Implementation

**How would you implement a minimal TRL integration in Python?**

Key interfaces include SFTTrainer, SFTConfig, DPOTrainer.

Setup · trl · datasets · torch · accelerate · MODEL pointing to a small compatible causal checkpoint

Syntax checked only. Exercise the integration in a test environment.

```python
import os
from datasets import Dataset
from trl import SFTConfig, SFTTrainer

ds = Dataset.from_dict({"text":["Order A is ready.", "Order B is pending."]})
args = SFTConfig(output_dir="demo-sft", per_device_train_batch_size=1,
                 max_steps=1, report_to="none", bf16=False, fp16=False,
                 save_strategy="no")
trainer = SFTTrainer(model=os.environ["MODEL"], args=args, train_dataset=ds)
print(trainer.train().training_loss)
```

### 18.4 · Decision

**When would you choose TRL, and when would you switch?**

Standardized training workflows reduce custom loss and batching code. Choose RAG for frequently changing facts. Use PEFT inside TRL when parameter storage is the bottleneck.

### 18.5 · Performance

**How would you benchmark and scale TRL?**

Compare useful supervised tokens per second. Check packing boundaries, use accumulation for memory limits and shard training state when necessary.

### 18.6 · Debugging

**How can training loss fall while chat quality deteriorates?**

Decode a prepared batch and inspect ignored labels. A long user prompt can dominate the loss. Verify assistant masking support in the chat template and evaluate unseen conversations.

### 18.7 · Advanced follow-up

**What batch size does gradient accumulation actually give you?**

With two sequences per device, four data-parallel replicas and eight accumulation steps, a full update sees 64 sequences. Count unmasked tokens too because sequence lengths vary. Tensor-parallel ranks do not multiply independent examples.

<a id="f19"></a>

## 19. vLLM

Inference and routing · Widely adopted · [Official reference](https://docs.vllm.ai/en/latest/getting_started/quickstart/) · [Python file](framework_lab/f19.py)

### 19.1 · Purpose

**What problem would justify vLLM in a production architecture?**

An inference engine for serving many concurrent model requests. Use it for multi-user chat with variable response lengths.

### 19.2 · Architecture

**How does vLLM execute work, and which components own it?**

The scheduler admits work as sequences finish. PagedAttention manages KV cache in blocks. LLM.generate accepts prompt batches and SamplingParams defines decoding limits.

### 19.3 · Implementation

**How would you implement a minimal vLLM integration in Python?**

Key interfaces include LLM.generate, SamplingParams.

Setup · vllm · compatible accelerator environment · MODEL

Syntax checked only. Exercise the integration in a test environment.

```python
import os
from vllm import LLM, SamplingParams

engine = LLM(model=os.environ["MODEL"], max_model_len=1024)
params = SamplingParams(temperature=0, max_tokens=24)
for item in engine.generate(["Explain caching.", "Explain batching."], params):
    print(item.outputs[0].text)
```

### 19.4 · Decision

**When would you choose vLLM, and when would you switch?**

Continuous batching improves accelerator utilization under concurrent load. For a single CPU laptop consider llama.cpp. Large contexts can exhaust KV capacity even if weights fit.

### 19.5 · Performance

**How would you benchmark and scale vLLM?**

Plot time to first token and inter-token latency against offered load. Replicate for throughput and use tensor parallelism when a model needs multiple devices, measuring communication overhead.

### 19.6 · Debugging

**Why is first-token latency rising while decode speed stays stable?**

Separate queue delay from prefill. Look for long new prompts and exhausted cache blocks. Test bounded prompt sizes and chunked prefill on the same traffic mix.

### 19.7 · Advanced follow-up

**How do you measure capacity when request lengths vary?**

Replay arrival times and joint prompt and output lengths. Increase offered load until the tail first-token or decode objective fails. Report successful requests per second within both objectives and the rejection rate.

<a id="f20"></a>

## 20. SGLang

Inference and routing · Emerging · [Official reference](https://docs.sglang.ai/basic_usage/openai_api.html) · [Python file](framework_lab/f20.py)

### 20.1 · Purpose

**What problem would justify SGLang in a production architecture?**

A model serving runtime for concurrent generation, including workloads with shared prompt prefixes such as repeated document analysis.

### 20.2 · Architecture

**How does SGLang execute work, and which components own it?**

An HTTP frontend submits requests to a scheduler. RadixAttention can reuse KV blocks along matching token prefixes. The decoder generates each continuation separately.

### 20.3 · Implementation

**How would you implement a minimal SGLang integration in Python?**

Key interfaces include POST /v1/chat/completions, chat.completions.create.

Setup · openai · running SGLang OpenAI-compatible server at port 30000 · MODEL

Syntax checked only. Exercise the integration in a test environment.

```python
import os
from openai import OpenAI

client = OpenAI(base_url="http://localhost:30000/v1", api_key="local", timeout=30)
for topic in ("cost", "latency"):
    reply = client.chat.completions.create(model=os.environ["MODEL"],
        messages=[{"role":"system","content":"Explain inference in one sentence."},
                  {"role":"user","content":topic}], max_tokens=40)
    print(reply.choices[0].message.content)
```

### 20.4 · Decision

**When would you choose SGLang, and when would you switch?**

Shared-prefix workloads can avoid repeated prefill work. Compare vLLM using the same model and traffic. Unique prefixes, cache eviction and replica routing can erase reuse gains.

### 20.5 · Performance

**How would you benchmark and scale SGLang?**

Record prefix hit tokens and latency for cold and warm runs. Use locality-aware routing only while queues stay balanced and the security boundary allows reuse.

### 20.6 · Debugging

**Why did caching stop helping after adding request IDs?**

A changing first token breaks prefix identity. Move volatile metadata outside the prompt when safe, preserve stable instructions and compare tokenized prefixes on the same replica.

### 20.7 · Advanced follow-up

**What is the theoretical saving for ten requests sharing a 900-token prefix and 100 unique tokens each?**

Without reuse, prefill sees 10,000 tokens. Perfect reuse processes 900 + 10 × 100 = 1,900 tokens. The 81% saving is a token count estimate. Decode cost, cache lookup and batching change elapsed time.

<a id="f21"></a>

## 21. Ollama

Inference and routing · Widely adopted · [Official reference](https://docs.ollama.com/api/chat) · [Python file](framework_lab/f21.py)

### 21.1 · Purpose

**What problem would justify Ollama in a production architecture?**

A local model manager and inference service. Use it for developer prototypes or offline assistants on controlled devices.

### 21.2 · Architecture

**How does Ollama execute work, and which components own it?**

The daemon resolves a model name, loads a runner and applies the model template. The chat endpoint emits a stream by default or a single JSON response when disabled.

### 21.3 · Implementation

**How would you implement a minimal Ollama integration in Python?**

Key interfaces include POST /api/chat, keep_alive, stream.

Setup · httpx · local Ollama daemon and previously pulled MODEL

Syntax checked only. Exercise the integration in a test environment.

```python
import os, httpx

r = httpx.post("http://localhost:11434/api/chat", timeout=90, json={
    "model":os.environ["MODEL"], "stream":False, "keep_alive":"5m",
    "messages":[{"role":"user","content":"Define prefill."}]})
r.raise_for_status()
data = r.json()
print(data["message"]["content"], data.get("load_duration"))
```

### 21.4 · Decision

**When would you choose Ollama, and when would you switch?**

Simple model distribution and an HTTP boundary reduce local setup. For high-throughput shared GPUs benchmark vLLM. Workstation memory and model switching can dominate latency.

### 21.5 · Performance

**How would you benchmark and scale Ollama?**

Separate load_duration from eval_duration. Control model residency and queue requests per host before routing to more hosts.

### 21.6 · Debugging

**Why is the first request after lunch slow?**

Inspect load duration and memory pressure. Compare warm and cold runs. Extend keep_alive only if retaining the model leaves enough capacity for other workloads.

### 21.7 · Advanced follow-up

**How do you calculate decode speed from a response?**

Divide eval_count by eval_duration in seconds. For 120 tokens and 3 billion nanoseconds the result is 40 tokens per second. Exclude model loading and prompt evaluation from that figure and report end-to-end time separately.

<a id="f22"></a>

## 22. llama.cpp

Inference and routing · Mature · [Official reference](https://github.com/ggml-org/llama.cpp/tree/master/tools/server) · [Python file](framework_lab/f22.py)

### 22.1 · Purpose

**What problem would justify llama.cpp in a production architecture?**

A C/C++ inference runtime with CPU and accelerator backends. Use it for edge deployments with a fixed memory envelope.

### 22.2 · Architecture

**How does llama.cpp execute work, and which components own it?**

llama-server loads a GGUF model, tokenizes input, schedules slots and evaluates layers across configured devices. Quantized weights reduce storage while the KV cache grows with context.

### 22.3 · Implementation

**How would you implement a minimal llama.cpp integration in Python?**

Key interfaces include llama-server, POST /v1/chat/completions.

Setup · httpx · local llama-server on port 8080 with a chat-capable GGUF and MODEL alias

Syntax checked only. Exercise the integration in a test environment.

```python
import os, httpx

r = httpx.post("http://localhost:8080/v1/chat/completions", timeout=60,
    json={"model":os.environ["MODEL"], "max_tokens":48, "temperature":0,
          "messages":[{"role":"user","content":"Explain GGUF briefly."}]})
r.raise_for_status()
print(r.json()["choices"][0]["message"]["content"])
```

### 22.4 · Decision

**When would you choose llama.cpp, and when would you switch?**

Fine control over offload, thread counts and quantization supports constrained machines. Ollama simplifies local model management. Manual build flags, templates and hardware tuning cost engineering time.

### 22.5 · Performance

**How would you benchmark and scale llama.cpp?**

Measure resident memory and tokens per second across thread and offload settings. Bound concurrent slots per device and replicate across hosts for independent traffic.

### 22.6 · Debugging

**The smaller quantization is slower. What would you test?**

Check kernel support, memory bandwidth, offload boundaries and CPU oversubscription. Compare equal contexts and warm runs before changing precision again.

### 22.7 · Advanced follow-up

**Will a 7B four-bit model fit in 4 GB?**

Raw four-bit weights alone occupy about 3.5 decimal GB. Quantization metadata, higher-precision tensors, KV cache, runtime buffers and the operating system need space. Measure actual resident memory at maximum context before committing.

<a id="f23"></a>

## 23. LiteLLM

Inference and routing · Widely adopted · [Official reference](https://docs.litellm.ai/docs/routing) · [Python file](framework_lab/f23.py)

### 23.1 · Purpose

**What problem would justify LiteLLM in a production architecture?**

A provider adapter and gateway for consistent request handling, quotas and failover. Use it for shared access across application teams.

### 23.2 · Architecture

**How does LiteLLM execute work, and which components own it?**

A Router maps logical model names to deployments. It translates parameters, selects a deployment and can apply retry or fallback policies. A proxy centralizes these controls across languages.

### 23.3 · Implementation

**How would you implement a minimal LiteLLM integration in Python?**

Key interfaces include Router, completion, fallbacks.

Setup · litellm · OPENAI_API_KEY and two supported model IDs in MODEL and BACKUP

Syntax checked only. Exercise the integration in a test environment.

```python
import os
from litellm import Router

models = [{"model_name":name, "litellm_params":{"model":"openai/"+os.environ[key]}}
          for name,key in [("main","MODEL"),("backup","BACKUP")]]
router = Router(model_list=models, num_retries=0, fallbacks=[{"main":["backup"]}])
result = router.completion(model="main", messages=[{"role":"user","content":"Say OK"}])
print(result.choices[0].message.content)
```

### 23.4 · Decision

**When would you choose LiteLLM, and when would you switch?**

A stable client surface simplifies routing changes. Use a native client for unique provider features. Common request fields do not ensure identical tool semantics, privacy or pricing.

### 23.5 · Performance

**How would you benchmark and scale LiteLLM?**

Count physical attempts per logical request. Coordinate quotas across gateways and avoid simultaneous retries in the application and proxy.

### 23.6 · Debugging

**Why did fallback increase spend during a provider outage?**

Inspect nested retries, more expensive deployments and duplicated streamed requests. Set a total attempt and time budget, then fail closed if no compliant deployment remains.

### 23.7 · Advanced follow-up

**How many physical attempts can nested retries produce?**

If an application makes three attempts and each gateway attempt can call two deployments twice, the upper bound is 12 provider calls for one logical request. Assign one retry owner and propagate deadlines.

<a id="f24"></a>

## 24. Pinecone

Vector search · Widely adopted · [Official reference](https://docs.pinecone.io/guides/search/semantic-search) · [Python file](framework_lab/f24.py)

### 24.1 · Purpose

**What problem would justify Pinecone in a production architecture?**

A managed vector search service. Choose it when a team needs hosted retrieval without running its own database fleet.

### 24.2 · Architecture

**How does Pinecone execute work, and which components own it?**

An index defines dimension and metric. upsert stores IDs, vectors and metadata in a namespace. query searches one namespace with optional metadata predicates and returns ranked matches.

### 24.3 · Implementation

**How would you implement a minimal Pinecone integration in Python?**

Key interfaces include Pinecone.Index, upsert, query.

Setup · pinecone · PINECONE_API_KEY and INDEX_HOST for a two-dimensional test index with vectors in namespace demo

Syntax checked only. Exercise the integration in a test environment.

```python
import os
from pinecone import Pinecone
pc = Pinecone(api_key=os.environ["PINECONE_API_KEY"])
index = pc.Index(host=os.environ["INDEX_HOST"])
hits = index.query(namespace="demo", vector=[1.0,0.0], top_k=3,
                   filter={"active":{"$eq":True}}, include_metadata=True)
print([m.id for m in hits.matches])
```

### 24.4 · Decision

**When would you choose Pinecone, and when would you switch?**

Managed capacity and namespace separation simplify operations. Choose pgvector for transactional joins. Network calls, service charges and write visibility must be accounted for.

### 24.5 · Performance

**How would you benchmark and scale Pinecone?**

Batch upserts and measure freshness and p95 by namespace. Route requests using trusted identity and cap hot-tenant concurrency.

### 24.6 · Debugging

**A new document is missing immediately after ingestion. How do you triage?**

Confirm the index host, namespace, dimension and ID. Check visibility by ID with bounded backoff before debugging similarity or lowering score thresholds.

### 24.7 · Advanced follow-up

**How would you change embedding dimensions without downtime?**

Create a second index, backfill versioned vectors and replay writes and deletes. Shadow queries with the correct encoder for each index, compare recall, then switch the index and encoder together. Keep a rollback window.

<a id="f25"></a>

## 25. ChromaDB

Vector search · Widely adopted · [Official reference](https://docs.trychroma.com/docs/querying-collections/query-and-get) · [Python file](framework_lab/f25.py)

### 25.1 · Purpose

**What problem would justify ChromaDB in a production architecture?**

A vector database with embedded and service modes. It is useful for rapid RAG prototyping and local retrieval tests.

### 25.2 · Architecture

**How does ChromaDB execute work, and which components own it?**

A collection stores vectors with IDs, metadata and optional text. query ranks neighbors for each supplied vector. get retrieves matching records without similarity ranking.

### 25.3 · Implementation

**How would you implement a minimal ChromaDB integration in Python?**

Key interfaces include create_collection, add, query, get.

Setup · chromadb · ephemeral local collection

Local run · ['a']

```python
import chromadb
from uuid import uuid4
from chromadb.config import Settings
client = chromadb.EphemeralClient(Settings(anonymized_telemetry=False))
c = client.create_collection("demo"+uuid4().hex, embedding_function=None)
c.add(ids=["a","b"], embeddings=[[1.,0.],[0.,1.]],
      metadatas=[{"scope":"demo"},{"scope":"other"}])
print(c.query(query_embeddings=[[1.,0.]], where={"scope":"demo"},
              n_results=1)["ids"][0])
```

### 25.4 · Decision

**When would you choose ChromaDB, and when would you switch?**

An embedded collection makes retrieval tests independent of a model or network. For complex transactional updates prefer pgvector. A process-local test cannot demonstrate distributed durability.

### 25.5 · Performance

**How would you benchmark and scale ChromaDB?**

Batch inserts and measure memory growth and query latency under writes. Use a dedicated service for shared clients and test recovery on persisted data.

### 25.6 · Debugging

**Why did a second query appear to lose hits?**

Results are grouped by input vector. Check the outer batch dimension, metadata type and distance direction before changing the index.

### 25.7 · Advanced follow-up

**How do you test that metadata isolation actually works?**

Insert two identical vectors with different tenant labels. Query under each identity and assert every ID is in the permitted set. Repeat with missing scope and require an application denial before query execution.

<a id="f26"></a>

## 26. FAISS

Vector search · Mature · [Official reference](https://github.com/facebookresearch/faiss/wiki/Getting-started) · [Python file](framework_lab/f26.py)

### 26.1 · Purpose

**What problem would justify FAISS in a production architecture?**

A similarity search library for in-process vector indexes. Use exact search to create a recall baseline for approximate systems.

### 26.2 · Architecture

**How does FAISS execute work, and which components own it?**

IndexFlatIP compares the query with every stored vector. Normalizing both sides makes inner product equal cosine similarity for nonzero vectors. IVF narrows candidates and product quantization compresses them.

### 26.3 · Implementation

**How would you implement a minimal FAISS integration in Python?**

Key interfaces include IndexFlatIP, normalize_L2, search.

Setup · faiss-cpu · numpy · local

Syntax checked only. Exercise the integration in a test environment.

```python
import numpy as np, faiss
x = np.array([[3,0],[0,1]], dtype="float32")
q = np.array([[1,1.5]], dtype="float32")
for a in (x,q):
    if (np.linalg.norm(a,axis=1)==0).any():
        raise ValueError("zero vector")
    faiss.normalize_L2(a)
index = faiss.IndexFlatIP(2)
index.add(x)
scores, ids = index.search(q, 1)
print(ids.tolist(), scores.tolist())
```

### 26.4 · Decision

**When would you choose FAISS, and when would you switch?**

You control the index and can measure an exact reference without a service. Choose Qdrant for managed record updates and payload filters. FAISS alone leaves access control, ID mapping and recovery to the host.

### 26.5 · Performance

**How would you benchmark and scale FAISS?**

Flat search costs O(nd) per query for n vectors of dimension d. Batch queries, shard disjoint IDs and merge comparable scores globally.

### 26.6 · Debugging

**Why are long documents winning every search?**

Inspect embedding norms. Normalize both sides when cosine is intended, handle zero vectors explicitly and rebuild an index populated with unnormalized vectors.

### 26.7 · Advanced follow-up

**What is the raw memory footprint of ten million 768-dimensional float32 vectors?**

10,000,000 × 768 × 4 equals 30.72 decimal GB, about 28.6 GiB. Plan extra space for identifiers, graph links, metadata and temporary rebuilds. Compare compressed recall against the flat baseline.

<a id="f27"></a>

## 27. Qdrant

Vector search · Mature · [Official reference](https://github.com/qdrant/qdrant-client) · [Python file](framework_lab/f27.py)

### 27.1 · Purpose

**What problem would justify Qdrant in a production architecture?**

A vector database for similarity search with structured payload constraints. Use it for filtered catalogs or tenant-scoped document retrieval.

### 27.2 · Architecture

**How does Qdrant execute work, and which components own it?**

Collections store points with vectors and payloads. query_points combines a vector with a Filter. Payload indexes help the server estimate selectivity and choose search strategies.

### 27.3 · Implementation

**How would you implement a minimal Qdrant integration in Python?**

Key interfaces include create_collection, upsert, query_points.

Setup · qdrant-client · local memory mode

Syntax checked only. Exercise the integration in a test environment.

```python
from qdrant_client import QdrantClient, models as m
c = QdrantClient(":memory:")
c.create_collection("docs", vectors_config=m.VectorParams(size=2, distance=m.Distance.COSINE))
c.upsert("docs", points=[m.PointStruct(id=1, vector=[1.,0.], payload={"org":"A"})])
scope = m.Filter(must=[m.FieldCondition(key="org", match=m.MatchValue(value="A"))])
print([p.id for p in c.query_points("docs", query=[1.,0.], query_filter=scope,
                                    limit=1).points])
```

### 27.4 · Decision

**When would you choose Qdrant, and when would you switch?**

Filter-aware retrieval avoids discarding most candidates in application code. FAISS is simpler for immutable arrays. Payload indexing and distributed replicas add memory and operational cost.

### 27.5 · Performance

**How would you benchmark and scale Qdrant?**

Build indexes on frequent filter fields. Benchmark recall by selectivity, shard for capacity and replicate for read availability. Local mode cannot benchmark server HNSW.

### 27.6 · Debugging

**How do you diagnose poor recall only on narrow filters?**

Compute exact top-k inside the allowed subset. Check field types and index coverage, then compare search effort and exact scans for small subsets.

### 27.7 · Advanced follow-up

**When should you increase HNSW search effort?**

After validating scope and ground truth, sweep hnsw_ef at fixed top-k. Plot p95 versus recall for each filter selectivity band. Stop where the marginal recall gain no longer justifies latency.

<a id="f28"></a>

## 28. Weaviate

Vector search · Mature · [Official reference](https://docs.weaviate.io/weaviate/search/hybrid) · [Python file](framework_lab/f28.py)

### 28.1 · Purpose

**What problem would justify Weaviate in a production architecture?**

A database that combines object properties, inverted indexes and vector search. Useful when customers search by both SKU and description.

### 28.2 · Architecture

**How does Weaviate execute work, and which components own it?**

A collection query can run BM25 and vector retrieval together. The configured fusion method merges results and alpha shifts weight toward semantic similarity as it increases.

### 28.3 · Implementation

**How would you implement a minimal Weaviate integration in Python?**

Key interfaces include collections.use, query.hybrid, MetadataQuery.

Setup · weaviate-client v4 · local server with gRPC and HTTP · Article collection with text property and two-dimensional vectors

Syntax checked only. Exercise the integration in a test environment.

```python
import weaviate
from weaviate.classes.query import MetadataQuery
with weaviate.connect_to_local() as client:
    docs = client.collections.use("Article")
    hits = docs.query.hybrid(query="AB12", vector=[1.,0.], alpha=0.35,
                             limit=3, return_metadata=MetadataQuery(score=True))
    for hit in hits.objects:
        print(hit.uuid, hit.metadata.score)
```

### 28.4 · Decision

**When would you choose Weaviate, and when would you switch?**

One hybrid query exposes both lexical and semantic evidence. For SQL-heavy products choose pgvector. Hybrid scores depend on candidate sets and fusion settings, making global thresholds fragile.

### 28.5 · Performance

**How would you benchmark and scale Weaviate?**

Benchmark lexical, vector and mixed queries independently. Size shard memory for both indexes and measure replication lag under ingestion.

### 28.6 · Debugging

**How do you tune alpha after exact IDs stop ranking first?**

Build separate ID and paraphrase evaluation slices. Sweep alpha and inspect component scores. Route exact identifiers through a deterministic property lookup when required.

### 28.7 · Advanced follow-up

**What happens when alpha is zero or one?**

Zero emphasizes the keyword branch exclusively and one the vector branch. Use both as baselines. Compare the mixed setting using rank metrics on fixed queries instead of comparing raw fusion scores across queries.

<a id="f29"></a>

## 29. Milvus

Vector search · Mature · [Official reference](https://milvus.io/docs/quickstart.md) · [Python file](framework_lab/f29.py)

### 29.1 · Purpose

**What problem would justify Milvus in a production architecture?**

A vector database with local and distributed deployment options. Use the distributed system for large collections and independently provisioned search infrastructure.

### 29.2 · Architecture

**How does Milvus execute work, and which components own it?**

MilvusClient writes rows into collections. Distributed deployments organize data in segments. Query workers search relevant growing and sealed data and merge ranked candidates.

### 29.3 · Implementation

**How would you implement a minimal Milvus integration in Python?**

Key interfaces include MilvusClient, create_collection, insert, search.

Setup · pymilvus[milvus-lite] · supported Linux or macOS host · temporary demo database

Syntax checked only. Exercise the integration in a test environment.

```python
from tempfile import TemporaryDirectory
from pathlib import Path
from pymilvus import MilvusClient

with TemporaryDirectory() as folder:
    db = MilvusClient(str(Path(folder)/"demo.db"))
    try:
        db.create_collection(collection_name="docs", dimension=2, metric_type="COSINE")
        db.insert(collection_name="docs", data=[{"id":1,"vector":[1.,0.]}])
        print(db.search(collection_name="docs", data=[[1.,0.]], limit=1,
                        consistency_level="Strong"))
    finally:
        db.close()
```

### 29.4 · Decision

**When would you choose Milvus, and when would you switch?**

Several index families let a team tune memory, recall and search effort. Choose Chroma for a small local fixture. Distributed Milvus requires attention to segment lifecycle, consistency and resource scheduling.

### 29.5 · Performance

**How would you benchmark and scale Milvus?**

Measure search during ingestion and compaction. Scale query capacity for reads and tune index construction resources independently. Recheck on a real cluster.

### 29.6 · Debugging

**Why is bulk-loaded search faster than continuous ingestion?**

Compare segment counts, growing data volume and index readiness. Batch small writes and monitor compaction backlog before adding replicas.

### 29.7 · Advanced follow-up

**When would you choose strong consistency for a search?**

Use it for workflows that must see an acknowledged update before answering. Compare freshness and tail latency against weaker settings under concurrent writes. Authorization should still consult an authoritative policy source.

<a id="f30"></a>

## 30. pgvector

Vector search · Widely adopted · [Official reference](https://github.com/pgvector/pgvector-python) · [Python file](framework_lab/f30.py)

### 30.1 · Purpose

**What problem would justify pgvector in a production architecture?**

A PostgreSQL extension bringing vector types and distance operators into relational transactions. Use it where document metadata and access policies already live in SQL.

### 30.2 · Architecture

**How does pgvector execute work, and which components own it?**

The Python adapter binds vectors. ORDER BY with a distance operator and LIMIT can use a matching HNSW or IVFFlat operator class. Exact scans remain useful for small scopes.

### 30.3 · Implementation

**How would you implement a minimal pgvector integration in Python?**

Key interfaces include register_vector, CREATE INDEX USING hnsw, <=>.

Setup · psycopg[binary] · pgvector · numpy · DATABASE_URL for PostgreSQL with vector extension enabled

Syntax checked only. Exercise the integration in a test environment.

```python
import os, numpy as np, psycopg
from pgvector.psycopg import register_vector

with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
    register_vector(conn)
    conn.execute("CREATE TEMP TABLE docs (id int, org text, emb vector(2))")
    conn.execute("INSERT INTO docs VALUES (1, 'A', '[1,0]')")
    sql = "SELECT id FROM docs WHERE org=%s ORDER BY emb <=> %s LIMIT 3"
    print(conn.execute(sql, ("A", np.array([1.,0.], dtype=np.float32))).fetchall())
```

### 30.4 · Decision

**When would you choose pgvector, and when would you switch?**

Document and embedding changes can commit together, and row-level security can govern search. Consider Qdrant for independently scaled search. Index builds and vector scans compete with transactional traffic.

### 30.5 · Performance

**How would you benchmark and scale pgvector?**

Inspect EXPLAIN ANALYZE, buffer reads and filtered recall. Use partial indexes or partitioning for stable scopes and test replica freshness.

### 30.6 · Debugging

**Why did adding a tenant predicate return fewer than k rows?**

Approximate candidates may be filtered after scanning. Compare exact results and try iterative scans on supported versions or an exact plan for small tenants. Preserve authorization predicates.

### 30.7 · Advanced follow-up

**Why might a cosine query ignore a vector index?**

Check that the operator class is vector_cosine_ops and the SQL sorts ascending by the raw cosine distance operator with LIMIT. A transformed similarity expression may prevent the intended plan. Inspect actual execution on realistic row counts.

<a id="f31"></a>

## 31. LangSmith

Tracing and lifecycle · Widely adopted · [Official reference](https://docs.langchain.com/langsmith/annotate-code) · [Python file](framework_lab/f31.py)

### 31.1 · Purpose

**What problem would justify LangSmith in a production architecture?**

A tracing and evaluation platform for LLM applications. Use it to convert failed support conversations into reproducible regression cases.

### 31.2 · Architecture

**How does LangSmith execute work, and which components own it?**

The traceable decorator records runs and nests instrumented calls under a parent. A dataset stores example inputs and references. Evaluators score new runs against those examples.

### 31.3 · Implementation

**How would you implement a minimal LangSmith integration in Python?**

Key interfaces include traceable, Client, evaluate.

Setup · langsmith · local wrapper by default · configure LANGSMITH_TRACING and LANGSMITH_API_KEY to export

Local run · Return within 30 days (tracing disabled)

```python
from langsmith import traceable

@traceable(run_type="retriever")
def retrieve(query: str):
    return [{"page_content":"Return within 30 days", "metadata":{"id":"p1"}}]

@traceable
def respond(query: str):
    return retrieve(query)[0]["page_content"]

print(respond("Return policy?"))
```

### 31.4 · Decision

**When would you choose LangSmith, and when would you switch?**

Run trees connect final answers to specific retrieval or tool decisions. Phoenix may fit an existing OpenTelemetry stack. Trace payload retention, redaction and sampling require explicit policy.

### 31.5 · Performance

**How would you benchmark and scale LangSmith?**

Measure export overhead and dropped traces. Sample routine traffic, retain selected failures under policy and limit evaluation concurrency separately.

### 31.6 · Debugging

**Why are child runs missing from a background job?**

Check trace configuration inside the worker and propagation across queues. Pass a supported parent context and flush before short-lived workers exit.

### 31.7 · Advanced follow-up

**How do you make one production failure into a stable test?**

Remove sensitive fields, freeze the allowed evidence and store the expected behavior in a dataset. Compare old and new runs using exact document assertions plus a quality rubric. Keep an unseen holdout for release decisions.

<a id="f32"></a>

## 32. Langfuse

Tracing and lifecycle · Widely adopted · [Official reference](https://langfuse.com/docs/observability/sdk/instrumentation) · [Python file](framework_lab/f32.py)

### 32.1 · Purpose

**What problem would justify Langfuse in a production architecture?**

An observability, prompt management and evaluation platform. Use it to connect prompt releases with production feedback.

### 32.2 · Architecture

**How does Langfuse execute work, and which components own it?**

A trace groups observations such as spans and generations. Active context links nested observations. Scores attach feedback and versioned prompts can be associated with generations.

### 32.3 · Implementation

**How would you implement a minimal Langfuse integration in Python?**

Key interfaces include get_client, start_as_current_observation, flush.

Setup · langfuse · configured LANGFUSE_PUBLIC_KEY, LANGFUSE_SECRET_KEY and LANGFUSE_BASE_URL

Syntax checked only. Exercise the integration in a test environment.

```python
from langfuse import get_client
client = get_client()
with client.start_as_current_observation(as_type="span", name="answer") as root:
    with client.start_as_current_observation(as_type="span", name="lookup") as child:
        child.update(output={"document_ids":["policy-1"]})
    root.update(output={"supported":True})
client.flush()
```

### 32.4 · Decision

**When would you choose Langfuse, and when would you switch?**

Prompt versions and production traces can share a review workflow. Choose MLflow when model experiments and registry lineage dominate. Running the ingestion and storage stack yourself creates operational work.

### 32.5 · Performance

**How would you benchmark and scale Langfuse?**

Batch exports and track ingestion delay. Cache prompt versions with bounded refresh and scale collectors independently of API workers.

### 32.6 · Debugging

**Why did latency improve while reported cost doubled?**

Inspect token usage, model identifiers, pricing configuration and duplicate nested instrumentation. Compare billed usage per successful request against trace totals.

### 32.7 · Advanced follow-up

**How do you roll back a prompt when clients cache versions?**

Move the deployment label to the last validated version. Invalidate or expire client caches, then group fresh traces by the actual resolved version. A label change alone cannot prove rollback completion.

<a id="f33"></a>

## 33. Arize Phoenix

Tracing and lifecycle · Mature · [Official reference](https://arize.com/docs/phoenix/tracing/how-to-tracing/setup-tracing) · [Python file](framework_lab/f33.py)

### 33.1 · Purpose

**What problem would justify Arize Phoenix in a production architecture?**

An observability and evaluation platform for AI traces. Use it to inspect retrieval and model spans across service boundaries.

### 33.2 · Architecture

**How does Arize Phoenix execute work, and which components own it?**

An OpenTelemetry provider exports spans to Phoenix. OpenInference conventions give model and retrieval spans domain meaning. Evaluations can be correlated with recorded traces.

### 33.3 · Implementation

**How would you implement a minimal Arize Phoenix integration in Python?**

Key interfaces include register, get_tracer, start_as_current_span.

Setup · arize-phoenix-otel · Phoenix collector reachable at PHOENIX_COLLECTOR_ENDPOINT

Syntax checked only. Exercise the integration in a test environment.

```python
from phoenix.otel import register

provider = register(project_name="interview", auto_instrument=False)
tracer = provider.get_tracer("demo")
with tracer.start_as_current_span("search") as span:
    span.set_attribute("openinference.span.kind", "RETRIEVER")
    span.set_attribute("demo.hit_count", 2)
provider.force_flush()
```

### 33.4 · Decision

**When would you choose Arize Phoenix, and when would you switch?**

Open instrumentation makes cross-framework investigations practical. Choose LangSmith for a team centered on its existing datasets. Generic spans need semantic attributes to support specialized views.

### 33.5 · Performance

**How would you benchmark and scale Arize Phoenix?**

Measure collector queue pressure and export failure rates. Batch telemetry and sample complete traces to preserve parent-child relationships.

### 33.6 · Debugging

**The UI shows timings but no token totals. Why?**

Inspect raw span attributes and check instrumentation versions. Ensure model spans include usage fields from final stream events and verify the collector preserves them.

### 33.7 · Advanced follow-up

**Why does one request appear as two unrelated traces?**

Check W3C trace context injection and extraction at the queue or HTTP boundary. Validate trace IDs on both sides and start the worker span under the extracted context. Never put raw prompts into baggage.

<a id="f34"></a>

## 34. Ragas

Evaluation and regression · Widely adopted · [Official reference](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/context_precision/) · [Python file](framework_lab/f34.py)

### 34.1 · Purpose

**What problem would justify Ragas in a production architecture?**

A metric library for retrieval and generated responses. Use it to isolate ranking quality from answer quality in RAG experiments.

### 34.2 · Architecture

**How does Ragas execute work, and which components own it?**

ContextPrecision compares ranked chunks with a reference using a judge and rewards relevant chunks placed early. Faithfulness separately evaluates support for answer claims in evidence.

### 34.3 · Implementation

**How would you implement a minimal Ragas integration in Python?**

Key interfaces include llm_factory, ContextPrecision.ascore.

Setup · ragas · openai · OPENAI_API_KEY and a compatible judge MODEL

Syntax checked only. Exercise the integration in a test environment.

```python
import asyncio, os
from openai import AsyncOpenAI
from ragas.llms import llm_factory
from ragas.metrics.collections import ContextPrecision

async def main():
    async with AsyncOpenAI() as client:
        judge = llm_factory(os.environ["MODEL"], client=client)
        result = await ContextPrecision(llm=judge).ascore(
            user_input="Return period?", reference="30 days",
            retrieved_contexts=["Returns within 30 days.", "Free shipping."])
        print(result.value)

asyncio.run(main())
```

### 34.4 · Decision

**When would you choose Ragas, and when would you switch?**

Separate component scores help target the failing stage. Choose Promptfoo for declarative provider comparisons. Judge-based scores depend on prompts, model behavior and reference quality.

### 34.5 · Performance

**How would you benchmark and scale Ragas?**

Track judge calls per example and confidence intervals by slice. Cache by full input and judge revision, then run bounded parallel batches.

### 34.6 · Debugging

**Precision is high but answers omit required facts. What is missing?**

A single highly relevant chunk may omit other necessary evidence. Check context recall against required facts and test generation with an oracle evidence set.

### 34.7 · Advanced follow-up

**How does ranking affect average precision for relevant, irrelevant, relevant?**

Precision at the two relevant ranks is 1 and 2/3. Averaging those gives about 0.833 when both relevant items are counted. Moving both to the top gives 1. This says nothing about unseen required evidence.

<a id="f35"></a>

## 35. DeepEval

Evaluation and regression · Widely adopted · [Official reference](https://deepeval.com/docs/metrics-answer-relevancy) · [Python file](framework_lab/f35.py)

### 35.1 · Purpose

**What problem would justify DeepEval in a production architecture?**

An evaluation framework with test cases, metrics and test assertions. Use it for quality gates in a Python build.

### 35.2 · Architecture

**How does DeepEval execute work, and which components own it?**

LLMTestCase holds input and output. AnswerRelevancyMetric judges whether statements address the request and computes a score. assert_test can enforce a threshold in a test suite.

### 35.3 · Implementation

**How would you implement a minimal DeepEval integration in Python?**

Key interfaces include LLMTestCase, assert_test, AnswerRelevancyMetric.

Setup · deepeval · configured OpenAI key and supported judge MODEL

Syntax checked only. Exercise the integration in a test environment.

```python
import os
from deepeval import assert_test
from deepeval.metrics import AnswerRelevancyMetric
from deepeval.test_case import LLMTestCase

case = LLMTestCase(input="How long can I return an item?",
                   actual_output="You have 30 days to return it.")
metric = AnswerRelevancyMetric(threshold=0.8, model=os.environ["MODEL"])
assert_test(case, [metric])
```

### 35.4 · Decision

**When would you choose DeepEval, and when would you switch?**

Fits test-driven workflows with explicit failure conditions. Use ordinary assertions for exact invariants. Ragas is a useful alternative for retrieval-focused studies. Judge variance can make individual builds flaky.

### 35.5 · Performance

**How would you benchmark and scale DeepEval?**

Use a small stable gate on pull requests and run large suites asynchronously. Track judge errors separately from application failures.

### 35.6 · Debugging

**A wrong answer passed relevancy. How do you fix the suite?**

A topical answer can still be false. Add reference correctness or groundedness checks and deterministic numeric assertions for critical fields.

### 35.7 · Advanced follow-up

**Would you block a release on a single judge failure?**

Block deterministic contract violations immediately. For subjective metrics calibrate against human ratings, inspect borderline cases and use paired changes across a stable suite. Treat judge outages as inconclusive infrastructure errors.

<a id="f36"></a>

## 36. TruLens

Evaluation and regression · Mature · [Official reference](https://www.trulens.org/getting_started/quickstarts/quickstart/) · [Python file](framework_lab/f36.py)

### 36.1 · Purpose

**What problem would justify TruLens in a production architecture?**

An instrumentation and evaluation library for inspecting application components. Use it to study context relevance, groundedness and answer relevance together.

### 36.2 · Architecture

**How does TruLens execute work, and which components own it?**

Instrumented methods emit spans. TruApp records a named application version. Feedback functions or metrics consume selected inputs, outputs or retrieval context for scoring.

### 36.3 · Implementation

**How would you implement a minimal TruLens integration in Python?**

Key interfaces include TruApp, instrument, TruSession.

Setup · trulens · local recording with configured default store

Syntax checked only. Exercise the integration in a test environment.

```python
from trulens.apps.app import TruApp
from trulens.core.otel.instrument import instrument
from trulens.core.session import TruSession

class Policy:
    @instrument()
    def answer(self, question: str) -> str:
        return "Return within 30 days."

session = TruSession()
app = Policy()
recorder = TruApp(app, app_name="Policy", app_version="v1")
with recorder:
    print(app.answer("Return window?"))
```

### 36.4 · Decision

**When would you choose TruLens, and when would you switch?**

You can connect a score to a specific application component. Consider DeepEval for test-case assertions alone. A changed span structure can invalidate feedback selectors.

### 36.5 · Performance

**How would you benchmark and scale TruLens?**

Measure pending feedback jobs and judge latency. Move expensive scoring out of the request path and partition jobs by application version.

### 36.6 · Debugging

**All groundedness results are empty after a refactor. Where do you look?**

Inspect one trace for missing retrieval spans and changed output shape. Validate selector matches against fixtures and report scoring coverage alongside averages.

### 36.7 · Advanced follow-up

**How do you distinguish bad retrieval from unsupported generation?**

Inspect retrieved passages and answer claims separately. Relevant passages with unsupported claims point to synthesis. Irrelevant passages and a faithfully repeated wrong topic point to retrieval or routing. Confirm with gold contexts.

<a id="f37"></a>

## 37. MLflow

Tracing and lifecycle · Mature · [Official reference](https://mlflow.org/docs/latest/genai/tracing/app-instrumentation/manual-tracing/) · [Python file](framework_lab/f37.py)

### 37.1 · Purpose

**What problem would justify MLflow in a production architecture?**

A lifecycle platform for experiments, model artifacts, evaluation and traces. Use it to reproduce a release across embedding, prompt and model changes.

### 37.2 · Architecture

**How does MLflow execute work, and which components own it?**

Experiments group runs. Runs record parameters, metrics and artifacts. The trace decorator creates spans for application calls. Registry versions can identify promoted model artifacts.

### 37.3 · Implementation

**How would you implement a minimal MLflow integration in Python?**

Key interfaces include start_run, log_params, log_metric, trace.

Setup · mlflow · local tracking store or configured MLFLOW_TRACKING_URI

Syntax checked only. Exercise the integration in a test environment.

```python
import mlflow

@mlflow.trace
def retrieve(query: str):
    return ["policy-1"] if "return" in query else []

mlflow.set_experiment("retrieval-interview")
with mlflow.start_run():
    mlflow.log_params({"index":"v3","prompt":"v2"})
    ids = retrieve("return policy")
    mlflow.log_metric("hit_at_1", float(ids[:1] == ["policy-1"]))
    print(ids)
```

### 37.4 · Decision

**When would you choose MLflow, and when would you switch?**

Training and generative application evidence can share one tracking system. For prompt-centric reviewer workflows consider Langfuse. Logging a model alone leaves retrieval snapshots and prompt configuration untracked.

### 37.5 · Performance

**How would you benchmark and scale MLflow?**

Use a shared metadata database and artifact storage. Limit large payloads in traces and measure tracking write latency at peak load.

### 37.6 · Debugging

**Why can a reproduced run give different answers with the same weights?**

Compare tokenizer, generation configuration, index snapshot, template and environment. Save a release manifest and replay a frozen dataset with tolerances.

### 37.7 · Advanced follow-up

**How do you prevent a model rollback from using the wrong index?**

Promote a manifest keyed by model version, tokenizer revision, prompt digest, embedding ID and immutable index snapshot. Validate dimensions at startup and switch the manifest atomically. Run a sentinel query after promotion.

<a id="f38"></a>

## 38. Promptfoo

Evaluation and regression · Widely adopted · [Official reference](https://www.promptfoo.dev/docs/providers/python/) · [Python file](framework_lab/f38.py)

### 38.1 · Purpose

**What problem would justify Promptfoo in a production architecture?**

A declarative evaluation CLI for comparing prompts, providers and assertions. Use it to check routing behavior in CI.

### 38.2 · Architecture

**How does Promptfoo execute work, and which components own it?**

The runner expands test variables into prompts, invokes a provider such as a Python call_api function and grades the output using configured assertions. Results form a comparison matrix.

### 38.3 · Implementation

**How would you implement a minimal Promptfoo integration in Python?**

Key interfaces include call_api, providers, tests, promptfoo eval.

Setup · Python standard library for provider · Promptfoo CLI for the YAML suite

Local run · {'output': 'billing'} (Python provider only)

```python
def call_api(prompt, options, context):
    label = "billing" if "invoice" in prompt.casefold() else "general"
    return {"output":label}

if __name__ == "__main__":
    assert call_api("Invoice issue", {}, {})["output"] == "billing"
    print(call_api("Invoice issue", {}, {}))
```

### 38.4 · Decision

**When would you choose Promptfoo, and when would you switch?**

A versioned YAML file makes regression expectations reviewable. Use DSPy when the objective is automated program optimization. A broad prompt-by-provider matrix can multiply costs.

### 38.5 · Performance

**How would you benchmark and scale Promptfoo?**

Estimate calls as cases times prompts times providers before repeats and judges. Shard cases across workers while respecting provider quotas.

### 38.6 · Debugging

**The same test passes locally but fails in CI. What do you compare?**

Pin the CLI and Python environment. Inspect resolved variables, model alias, cache state and assertion parsing. Reproduce with one rendered prompt and a deterministic provider.

### 38.7 · Advanced follow-up

**How many provider calls are in a 6-prompt, 3-provider, 50-case suite repeated twice?**

The full matrix has 1,800 generation calls before caching or retries. One independent judge per response can raise that to 3,600 total calls. Run cheap deterministic assertions first.

<a id="f39"></a>

## 39. Guidance

Prompt programming and output control · Emerging · [Official reference](https://github.com/guidance-ai/guidance) · [Python file](framework_lab/f39.py)

### 39.1 · Purpose

**What problem would justify Guidance in a production architecture?**

A programming library for interleaving fixed text, choices and generated spans. Use it for a constrained routing decision within a longer prompt.

### 39.2 · Architecture

**How does Guidance execute work, and which components own it?**

A model object accumulates prompt state. select specifies legal choices. On a compatible backend the decoding engine restricts token continuations to valid paths and captures the named selection.

### 39.3 · Implementation

**How would you implement a minimal Guidance integration in Python?**

Key interfaces include models.Transformers, select, gen.

Setup · guidance · transformers · torch · MODEL pointing to a supported local causal model

Syntax checked only. Exercise the integration in a test environment.

```python
import os
from guidance import models, select
lm = models.Transformers(os.environ["MODEL"])
result = lm + "Ticket: Duplicate charge. Route: " + select(
    ["billing", "shipping", "review"], name="route")
print(result["route"])
```

### 39.4 · Decision

**When would you choose Guidance, and when would you switch?**

Fine-grained control lets a program branch immediately after a generated field. Use Instructor for provider-hosted schema validation when logits are unavailable. Backend support varies and a forced choice can hide uncertainty.

### 39.5 · Performance

**How would you benchmark and scale Guidance?**

Measure grammar preparation and per-token overhead. Reuse static constraints and separate model workers from request handlers.

### 39.6 · Debugging

**Every label is legal but ambiguous cases are misrouted. What changes?**

Add a review option and calibrate it on ambiguous examples. Check label distribution and errors by class before automating actions.

### 39.7 · Advanced follow-up

**What if two choices share a token prefix?**

Keep both paths legal until their token sequences diverge. Test labels with common prefixes and whitespace using the production tokenizer. Check the complete captured choice before routing.

<a id="f40"></a>

## 40. Instructor

Prompt programming and output control · Widely adopted · [Official reference](https://python.useinstructor.com/) · [Python file](framework_lab/f40.py)

### 40.1 · Purpose

**What problem would justify Instructor in a production architecture?**

A structured extraction library that maps provider responses into validated Python objects. Use it to convert invoices or tickets into typed records.

### 40.2 · Architecture

**How does Instructor execute work, and which components own it?**

from_provider configures a client. create sends the schema using the selected mode, validates the response and can return validation feedback to the model for bounded retries.

### 40.3 · Implementation

**How would you implement a minimal Instructor integration in Python?**

Key interfaces include from_provider, create, response_model.

Setup · instructor · pydantic · OPENAI_API_KEY and MODEL as a bare OpenAI model ID

Syntax checked only. Exercise the integration in a test environment.

```python
import os, instructor
from pydantic import BaseModel, Field

class Invoice(BaseModel):
    cents: int | None = Field(default=None, ge=0)

client = instructor.from_provider("openai/"+os.environ["MODEL"])
obj = client.create(response_model=Invoice, max_retries=2, messages=[
    {"role":"user","content":"Extract cents or null. Invoice total USD 12.50."}])
print(obj.model_dump())
```

### 40.4 · Decision

**When would you choose Instructor, and when would you switch?**

Pydantic validators express domain rules close to application code. Use Outlines for local decoding constraints. Retries cost tokens and a valid object can contain invented values.

### 40.5 · Performance

**How would you benchmark and scale Instructor?**

Measure successful objects per dollar and attempts per object. Queue bulk extraction, limit concurrency and quarantine exhausted cases.

### 40.6 · Debugging

**Why does a required field increase hallucinations?**

A missing source value leaves no honest schema path. Allow null, require source evidence and verify extracted amounts against original text.

### 40.7 · Advanced follow-up

**How many retries would you permit for invoice extraction?**

Start with a small total attempt budget and a wall-clock deadline. Retry repairable format errors with minimal feedback. Missing invoice evidence should yield null or human review. Never trigger payment from an unverified extraction.

<a id="f41"></a>

## 41. Outlines

Prompt programming and output control · Emerging · [Official reference](https://github.com/dottxt-ai/outlines) · [Python file](framework_lab/f41.py)

### 41.1 · Purpose

**What problem would justify Outlines in a production architecture?**

A structured generation library for constraining model output to a type, regex or schema. Use it for machine-readable local generation.

### 41.2 · Architecture

**How does Outlines execute work, and which components own it?**

from_transformers binds a tokenizer and model. A compatible local backend converts the requested format into constraints, tracks valid continuations and masks disallowed tokens during generation.

### 41.3 · Implementation

**How would you implement a minimal Outlines integration in Python?**

Key interfaces include from_transformers, Literal, Pydantic schemas.

Setup · outlines · transformers · torch · MODEL pointing to a supported local causal model

Syntax checked only. Exercise the integration in a test environment.

```python
import os, outlines
from typing import Literal
from transformers import AutoModelForCausalLM, AutoTokenizer

name = os.environ["MODEL"]
model = outlines.from_transformers(AutoModelForCausalLM.from_pretrained(name),
                                   AutoTokenizer.from_pretrained(name))
print(model("Classify: duplicate charge", Literal["billing","shipping","review"]))
```

### 41.4 · Decision

**When would you choose Outlines, and when would you switch?**

The decoder can prevent many format errors before sampling. Guidance is convenient for interleaving generated fields with program logic. Very complex schemas can be costly or unsupported.

### 41.5 · Performance

**How would you benchmark and scale Outlines?**

Benchmark cold constraint compilation and warm decode throughput. Reuse schemas and group compatible requests where the backend supports batching.

### 41.6 · Debugging

**Why did constrained output still fail downstream validation?**

Check truncation, unsupported schema rules and business constraints such as date ordering. Parse and validate again, then route ambiguous cases to review.

### 41.7 · Advanced follow-up

**Can a grammar guarantee that a citation exists?**

It can restrict syntax or enumerate a finite list of supplied IDs. It cannot prove the cited text supports the claim. Verify membership against authorized retrieval results and check entailment separately.
