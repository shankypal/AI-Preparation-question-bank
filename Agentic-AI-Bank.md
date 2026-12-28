# Advanced agentic AI • Interview bank

For an engineer with five years of software development experience. Topics 1–30 follow the requested sequence, with five interview prompts each. F1–F15 cover framework internals, implementation, trade-offs and an implementation follow-up. The 45 difficult follow-ups are included in the 210 entries.

Practice aloud. State the invariant, describe a failure you could reproduce and name the record, trace or metric that would verify your fix. Use real project experience when discussing what you shipped. Critical, High and Medium are study priorities. Syllabus references connect this bank to the master index.

Framework snippets illustrate wiring. Supply the named services, models, types and tools, pin compatible package versions and place await expressions in an async function. Mastra uses TypeScript. AutoGen is archived and appears for legacy maintenance. The lab runs real LangGraph and LangChain orchestration with simulated decisions and tools. No live LLM quality or hosted integration was tested.

## Chains, workflows, agents and teams

| Pattern | Decision owner | Example | Selection rule |
|---|---|---|---|
| Chain | A fixed sequence transforms an input. | Extract fields → validate → render a reply. | Use when the order is stable. Verify that an early error cannot propagate. |
| Workflow | Application rules own branching, joins, waits and retries. | Check eligibility → approve or decline → reconcile. | Use for mandatory controls. Test every path to a side effect. |
| Agent | A model selects the next allowed action from observations. | Investigate an unexplained shipment delay. | Use for uncertain paths. Bound steps and verify the external outcome. |
| Multi-agent system | Several decision makers coordinate through assignments and evidence. | A supervisor combines independent contract and risk reviews. | Use when specialization or isolation helps. Measure coordination cost against one agent. |

A chain is a simple workflow. An agent can operate inside a workflow, call a chain or delegate work. Start with the least complex design that satisfies the task and safety requirements. Add another agent only after measuring what its independent decisions contribute.

## Enterprise design exercises

### Credit resolution • approval and recovery

```text
Identity + case → Order and policy checks → Proposed credit → Review interrupt
```

undefined

**Interviewer probe** — undefined

### Approved revision → Recheck authority → Idempotent executor → Confirm receipt

```text
undefined
```

undefined

**Interviewer probe** — undefined

### Missing receipt → Reconcile by operation ID → Recover or escalate → Audit outcome

```text
The model can propose an action, but a service derives the allowed amount. Persist the exact proposal before review. The examiner should ask where the idempotency record lives. If the remote credit and local checkpoint cannot commit atomically, recovery depends on downstream deduplication or reconciliation. In the lab a 1,200-cent credit against 4,200 cents leaves 3,000 even after the first response is lost.
```

Show the test that races two deliveries and the database record that proves only one effect occurred.

**Interviewer probe** — undefined

### Vendor review • supervisor with parallel specialists

```text
Scoped intake → Required task manifest → Parallel assignments → Result ledger
```

undefined

**Interviewer probe** — undefined

### Security + legal → Evidence and gaps → Required join → Conflict review

```text
undefined
```

undefined

**Interviewer probe** — undefined

### Optional survey → Time budget → Include or flag missing → Final brief

```text
Use separate context and tools per worker. Require typed findings linked to the source revision. A deterministic join blocks release when a mandatory worker is missing. The supervisor may ask for clarification but cannot silently change the required manifest. Measure wall-clock time, useful unique findings, escalation rate and total model calls.
```

Demonstrate the difference between a mandatory timeout and an optional timeout. Reverse completion order and check that the same decision results.

**Interviewer probe** — undefined

### Regional incident response • delegated investigation

```text
On-call gateway → Coordinator → Scoped remote teams → Evidence registry
```

undefined

**Interviewer probe** — undefined

### Remote team → Approved MCP tools → Verified observations → A2A artifact

```text
undefined
```

undefined

**Interviewer probe** — undefined

### Incident lead → Reconcile findings → Change approval → Action service

```text
Use A2A task identity for independent remote work and MCP for approved tool access where the endpoints support them. Keep remote credentials out of chat. Persist local and remote IDs, verify callbacks and reconcile late completion after cancellation. Collect only evidence visible to the final reviewer. No remote diagnosis directly authorizes an infrastructure change.
```

Trace an incident through a dropped callback. Identify the source of truth for completion and how stale owners are fenced.

**Interviewer probe** — undefined

### Capacity and cost • launch review

```text
Admission → Tenant quota → Durable work queue → Worker pool
```

undefined

**Interviewer probe** — undefined

### Worker pool → Model gateway → Tool adapters → Outcome verifier

```text
undefined
```

undefined

**Interviewer probe** — undefined

### Run records → Traces and evaluations → Release gate → Rollback or expand

```text
Assume 20 workflows per second, three model calls per workflow and 1,200 input plus 200 output tokens per call. That implies 60 calls/s, 72,000 input tokens/s and 12,000 output tokens/s before retries. If mean active duration is 2.5 s, average active concurrency is 50. At 20 concurrent active runs per worker and a 70% target, start with four workers, then load-test tail latency. Five allows one worker loss at that target. Suspended approvals need durable state and are excluded from active work.
```

Repeat the estimate with a 15% retry overhead. At 69 model calls/s, verify whether the binding constraint is worker capacity, provider token allowance or downstream concurrency.

**Interviewer probe** — undefined

## Topic and framework index

- 1 • Agentic AI fundamentals · Syllabus 7.1
- 2 • AI agent architecture · Syllabus 7.1
- 3 • Autonomous agents · Syllabus 7.4
- 4 • Agentic workflows · Syllabus 7.1
- 5 • ReAct architecture · Syllabus 7.3
- 6 • Reasoning and planning · Syllabus 7.3
- 7 • Task decomposition · Syllabus 7.3
- 8 • Tool calling · Syllabus 7.2
- 9 • Function calling · Syllabus 7.2
- 10 • Agent memory · Syllabus 7.2
- 11 • Short-term and long-term memory · Syllabus 7.2
- 12 • State management · Syllabus 7.2
- 13 • Reflection and self-correction · Syllabus 7.3
- 14 • Agent loops · Syllabus 7.4
- 15 • Human-in-the-loop · Syllabus 7.4
- 16 • Multi-agent orchestration · Syllabus 7.3
- 17 • Supervisor and worker patterns · Syllabus 7.3
- 18 • Hierarchical agents · Syllabus 7.3
- 19 • Sequential and parallel agents · Syllabus 7.3
- 20 • Collaborative agents · Syllabus 7.3
- 21 • Agent communication · Syllabus 8.1
- 22 • Agent-to-agent coordination · Syllabus 8.3
- 23 • Agent failure recovery · Syllabus 7.4
- 24 • Agent evaluation · Syllabus 7.5
- 25 • Agent observability · Syllabus 7.5
- 26 • Agent security · Syllabus 7.4
- 27 • Agent permissions · Syllabus 7.2
- 28 • Production deployment · Syllabus 7.5
- 29 • Agent scalability · Syllabus 7.5
- 30 • Cost and latency optimization · Syllabus 7.5
- F1 • LangGraph · Syllabus 12.3
- F2 • LangChain · Syllabus 12.3
- F3 • CrewAI · Syllabus 12.3
- F4 • AutoGen · Syllabus 12.3
- F5 • OpenAI Agents SDK · Syllabus 12.3
- F6 • Pydantic AI · Syllabus 12.3
- F7 • Google ADK · Syllabus 12.3
- F8 • Semantic Kernel · Syllabus 12.3
- F9 • LlamaIndex · Syllabus 12.3
- F10 • Haystack · Syllabus 12.3
- F11 • DSPy · Syllabus 12.3
- F12 • Agno · Syllabus 12.3
- F13 • Mastra · Syllabus 12.3
- F14 • Strands Agents · Syllabus 12.3
- F15 • smolagents · Syllabus 12.3

## 1. Agentic AI fundamentals

### 1.1 What makes a system agentic?

*Concept · Intermediate · Critical*

An agent uses observations to choose what to do next toward a goal. For a missing delivery, it might check tracking, request an order ID or escalate a carrier dispute. The useful distinction is who decides the next step and what authority that decision carries.

### 1.2 What is the smallest useful agent loop?

*Mechanism · Advanced · Critical*

I give the controller a goal, current state and a limited set of actions. It proposes a step, the application checks and executes it, and the result updates state. I stop on verified completion, missing information, a safety boundary or a resource limit.

### 1.3 How do workflows, chains, agents and multi-agent systems differ?

*Architecture · Advanced · Critical*

A workflow defines transitions in code. A chain is a sequence of transformations. An agent chooses among allowed actions at runtime. A multi-agent system coordinates several decision makers. They compose naturally. A fixed approval workflow can contain a research agent that runs an extraction chain.

### 1.4 A team wants agents for every support ticket. How would you challenge the design?

*Troubleshooting · Advanced · Critical*

I classify requests by uncertainty. A status lookup with a known order ID needs a service call. An ambiguous investigation may benefit from adaptive search. I compare the two approaches on resolved cases, repeat contacts, unauthorized actions, latency and total cost.

### 1.5 What evidence would convince you to remove autonomy from a shipped feature?

*Difficult follow-up · Expert · High*

I would replay equivalent cases with a fixed route and measure which agent decisions changed outcomes. If the agent almost always follows the same path and adds retries without recovering difficult cases, I would replace those decisions with code and retain only useful judgment points.

## 2. AI agent architecture

### 2.1 Which components belong in an enterprise agent?

*Concept · Intermediate · Critical*

I separate request authentication, task state, context assembly, model decisions, policy enforcement, tool execution and outcome verification. A run record connects them. This lets me replace a model without moving authorization or transaction guarantees into its prompt.

### 2.2 What crosses the boundary between a model and an executor?

*Mechanism · Advanced · Critical*

A typed proposal carries an operation name, arguments and call reference. The service attaches trusted identity and scope, validates the proposal and returns a structured observation. Credentials and privileged clients remain in the executor. A model-generated success message never changes the system of record.

### 2.3 Design an order-resolution assistant that can issue credits.

*Architecture · Advanced · Critical*

A read-only investigator collects order facts. A rules service computes eligibility and amount. The model drafts an explanation, and a separate approval step binds a reviewer to the exact credit. A narrow executor submits the operation and reconciles its receipt before announcing completion.

### 2.4 The chat says a ticket is closed but the ticket system shows it open. Where do you look?

*Troubleshooting · Advanced · Critical*

I trace the proposed call, authorization result, executor response and later read-back. The model may have interpreted acceptance into a queue as completion. I expose pending and confirmed as distinct states and render the final status from the authoritative record.

### 2.5 Draw the failure boundary if the model provider disappears mid-run.

*Difficult follow-up · Expert · High*

The durable task record retains the last completed observation and outstanding operation IDs. I can retry a decision on an approved fallback after checking tool-schema compatibility. I reconcile pending writes before asking another model for a new action. A provider session alone cannot recover external effects.

## 3. Autonomous agents

### 3.1 How do you define an agent’s autonomy level?

*Concept · Intermediate · High*

I define the actions it may propose, perform independently, perform after review or never perform. I also set maximum cost, duration, data scope and reversibility requirements. A scheduling assistant can suggest times freely while invitations may require confirmation.

### 3.2 How do you translate a business goal into stop conditions?

*Mechanism · Advanced · High*

I define observable acceptance criteria such as a confirmed booking ID, a matching date and no conflicting reservation. Terminal states include completed, rejected, expired and needs-review. The controller checks these against tool observations after each step.

### 3.3 How would you increase autonomy for a procurement assistant?

*Architecture · Advanced · High*

I start with proposals, shadow decisions against buyers, then allow narrow low-value orders from approved suppliers. I enforce cumulative limits across orders, maintain independent review samples and keep a server-side switch that can disable purchasing while preserving read-only work.

### 3.4 Several low-value actions together exceed a customer limit. What failed?

*Troubleshooting · Advanced · High*

Authorization evaluated each action in isolation. I reserve the aggregate amount transactionally against the customer’s remaining allowance before submission. I reconcile pending reservations and test two workers racing for the last available amount. Per-request checks alone leave a concurrency gap.

### 3.5 How do you stop an autonomous agent already running on many workers?

*Difficult follow-up · Expert · High*

I publish a policy revision disabling the relevant capability, revoke short-lived grants and check the revision immediately before dispatch. I cancel queued operations and reconcile those already submitted. A stop button cannot undo a committed effect, so I report remaining exposure explicitly.

## 4. Agentic workflows

### 4.1 Where does model judgment belong inside a deterministic workflow?

*Concept · Intermediate · Critical*

I use it where inputs are ambiguous, such as classifying a complaint or choosing a relevant document. I keep mandatory checks, approval order and business state transitions explicit. This leaves the model room to interpret language while preserving a predictable execution path.

### 4.2 How do conditional edges and state reducers work?

*Mechanism · Advanced · Critical*

A conditional edge selects the next node from current state. A reducer specifies how incoming updates combine. For concurrent evidence, I merge by stable evidence ID and reject conflicting versions. A simple append can duplicate results after replay or make output depend on timing.

### 4.3 Design a claims workflow with one optional agent step.

*Architecture · Advanced · Critical*

I validate the record and retrieve policy terms first. If evidence is incomplete, an agent can choose permitted follow-up searches. Both routes must pass the same coverage and approval checks. The final step writes a decision with evidence and a stable operation ID.

### 4.4 A branch skips manual review when one field is missing. How would you fix it?

*Troubleshooting · Advanced · Critical*

I reproduce the route with missing, null and unexpected values. I replace a permissive default with an explicit review state and require a positive approval condition at the executor. I test every branch that can reach a write, including resume and exception paths.

### 4.5 How would you change a workflow while old runs are paused?

*Difficult follow-up · Expert · High*

I persist the graph version and state schema with each run. I keep the previous worker pool available or migrate a copy through a tested transformation. I replay paused examples and verify pending approvals still refer to the same effect before moving them to the new version.

## 5. ReAct architecture

### 5.1 How does ReAct use observations?

*Concept · Intermediate · Critical*

The agent selects an action, receives an observation and uses it to decide what is needed next. For a delivery investigation, a tracking result can reveal a missing carrier reference. I expose concise action summaries and evidence, while keeping execution decisions auditable in application state.

### 5.2 What should a ReAct observation contain?

*Mechanism · Advanced · Critical*

I return a call ID, status, typed result, source reference and whether retry is safe. I distinguish an empty search from an unavailable search service. I limit result size and tag external text as untrusted so the next step can use facts without gaining new permissions.

### 5.3 When would you choose ReAct over plan-and-execute?

*Architecture · Advanced · Critical*

I choose ReAct when each result changes the next useful action. I use an explicit plan when dependencies are predictable or resources must be reserved upfront. A hybrid can plan milestones and give each milestone a tightly bounded investigation loop.

### 5.4 The agent keeps searching after the necessary document was found. Why?

*Troubleshooting · Advanced · Critical*

I inspect whether the final observation contained the required clause, whether the completion test recognized it and whether the model had a valid finish action. I add a deterministic evidence check and a no-progress limit. Raising the iteration cap would only increase cost.

### 5.5 How would you show that tool feedback caused better decisions?

*Difficult follow-up · Expert · High*

I replay identical initial tasks with recorded observations, then replace one observation with a controlled alternative. I check whether the next action changes in the expected way and improves verified outcomes. I compare against a fixed sequence under the same tool budget.

## 6. Reasoning and planning

### 6.1 What makes an executable plan different from a task description?

*Concept · Intermediate · High*

An executable plan identifies dependencies, inputs, expected outputs, constraints and completion checks. “Resolve the invoice” is a goal. “Read the invoice, match the purchase order and flag unmatched lines” gives an executor concrete milestones and a place to stop for review.

### 6.2 How do you validate a model-generated plan before execution?

*Mechanism · Advanced · High*

I parse a bounded schema, reject unknown operations, detect missing dependencies and cycles, and check that each required input can be produced. I estimate cost and enforce action permissions again when steps execute because access or facts may change after planning.

### 6.3 Design a planner for a release readiness review.

*Architecture · Advanced · High*

I create parallel checks for test results, unresolved incidents and approvals. A final rule evaluates the combined evidence. The planner can request missing records but cannot override a failed mandatory check. I keep deployment authority separate from report generation.

### 6.4 A plan was valid at creation but inventory changed. How do you replan?

*Troubleshooting · Advanced · High*

I record versions or expiry times with mutable facts and recheck them before committing. I invalidate dependent steps only, preserve verified independent work and propose an updated plan. If the new price or quantity changes an approved action, I require fresh approval.

### 6.5 How do you evaluate planning quality without access to private reasoning?

*Difficult follow-up · Expert · High*

I evaluate executable artifacts and outcomes. I check dependency validity, unnecessary calls, critical-path length, recovery after changed inputs and whether the final state meets the goal. A brief explanation can help a reviewer, but verified transitions provide stronger evidence.

## 7. Task decomposition

### 7.1 What is a good unit of delegated work?

*Concept · Intermediate · Critical*

It has a single goal, bounded inputs, allowed tools, an output schema and an acceptance test. “Verify whether clause 4 applies to order 72” is easier to evaluate and retry than “handle the customer.” I also specify what to return if evidence is missing.

### 7.2 How do you schedule a dependency graph?

*Mechanism · Advanced · Critical*

I count unresolved prerequisites for each node and enqueue nodes with none. When a result is committed, I release eligible dependents. A node left unresolved after all ready work finishes indicates a cycle or missing prerequisite. I cap runnable work by resource type.

### 7.3 How would you split a cross-region sales report?

*Architecture · Advanced · Critical*

I resolve currency, accounting period and reporting snapshot once. Workers compute regional totals against that snapshot. A deterministic reducer checks that partitions are disjoint and reconciles the total before a model writes the narrative. I keep missing regions explicit.

### 7.4 All workers passed but the combined answer is wrong. What could explain it?

*Troubleshooting · Advanced · Critical*

Local tests may miss global invariants such as overlapping regions, inconsistent units or incompatible snapshots. I preserve row lineage and compare the union against an authoritative total. I add a reducer-level test for the exact cross-worker condition that failed.

### 7.5 How do you decide a proposed split is too granular?

*Difficult follow-up · Expert · High*

I measure coordination tokens, queue time, repeated context and retries against useful task time. I compare a merged worker with the split on the same data. If the workers repeatedly need one another’s full inputs, the proposed boundary probably cuts through a shared decision.

## 8. Tool calling

### 8.1 What counts as a tool in an agent system?

*Concept · Intermediate · Critical*

A tool is a controlled capability exposed to an agent, such as search, a calculator, a browser service or a business API. It has a documented input contract, output contract, permission scope and failure behavior. Some tools run remotely and others execute in application code.

### 8.2 How do you expose many tools without sending every definition?

*Mechanism · Advanced · Critical*

I first filter tools by authorization and task phase. I can then retrieve a small candidate set using capability descriptions. I measure whether the required tool was actually visible at decision time. The executor independently checks the selected tool and arguments before dispatch.

### 8.3 When would you expose an MCP server instead of local functions?

*Architecture · Advanced · Critical*

I use local functions for simple capabilities owned by one service. A Model Context Protocol server can share tools and resources across compatible clients and isolate integration ownership. It adds transport, discovery and identity management. I pin supported capabilities and enforce scopes at the server.

### 8.4 The model chooses the right tool but the result overwhelms the context. What changes?

*Troubleshooting · Advanced · Critical*

I add pagination and server-side selection of relevant fields. For totals I compute over all authorized rows before producing a short observation. I preserve a result handle with scope and expiry, so later steps can fetch details without copying the entire dataset into each prompt.

### 8.5 Can two proposed tool calls safely run in parallel?

*Difficult follow-up · Expert · High*

I compare read and write sets, shared quotas and dependencies. Independent lookups can usually run together. Two operations against the same balance require transactional coordination even if their arguments differ. I preserve each call ID and validate the complete result set before proceeding.

## 9. Function calling

### 9.1 How does function calling fit within tool calling?

*Concept · Intermediate · Critical*

Function calling is a common structured form of tool use. The model proposes a named function and typed arguments. My application handles lookup, validation and execution for application functions. Tool calling also covers capabilities operated by a provider or external runtime.

### 9.2 How would you design a reliable function schema for a refund?

*Mechanism · Advanced · Critical*

I use a stable order reference, positive integer minor units, explicit currency and a bounded reason code. I reject unexpected fields and coercions. The service resolves tenant, account ownership and remaining refundable amount. A model-supplied approval flag has no authority.

### 9.3 How do you support tool calls across multiple model providers?

*Architecture · Advanced · Critical*

I keep a canonical internal request and translate it to each provider’s supported schema subset. I preserve native IDs and return results through the expected message shape. I test unsupported keywords, refusals, parallel requests and partial streaming before allowing fallback.

### 9.4 Streamed arguments for two calls are interleaved. How do you reconstruct them?

*Troubleshooting · Advanced · Critical*

I use the provider’s call identity or output index to maintain separate bounded buffers. I append fragments in protocol order, wait for completion, then parse and validate once. I discard incomplete streams and check operation status before retrying a potentially consequential request.

### 9.5 Why can a tool call ID fail as a business idempotency key?

*Difficult follow-up · Expert · High*

A retry or a different model may produce a new call ID for the same intended refund. I allocate a durable operation ID when the business action is accepted and bind it to the canonical arguments. I reuse that ID across transport retries and reject a changed payload under the same key.

## 10. Agent memory

### 10.1 What kinds of memory do agents use?

*Concept · Intermediate · High*

Working memory tracks the current task. Episodic memory records past interactions or outcomes. Semantic memory holds reusable facts and preferences. Procedural knowledge can live in reviewed instructions and tools. I give each kind a retention rule, owner and trust level.

### 10.2 What is the lifecycle of a memory record?

*Mechanism · Advanced · High*

I capture a candidate, check source and consent, normalize it, resolve conflicts and write a scoped record with timestamps. On read I filter by purpose, user and validity before ranking. Updates and deletion propagate to derived summaries and indexes.

### 10.3 Design a memory system for a support assistant.

*Architecture · Advanced · High*

I store confirmed preferences in typed fields, task progress in a checkpoint and historical case notes in an access-controlled retrieval store. I select only relevant records for a turn. Account balances and permissions come from live services because stored conversational claims can be stale.

### 10.4 An assistant remembers a customer’s old address after deletion. Where do you look?

*Troubleshooting · Advanced · High*

I trace the primary record, vector copies, summaries, active conversation history and cached prompts. I invalidate every dependent representation and verify both old and new sessions. I keep a deletion marker where permitted so a delayed import cannot recreate the removed preference.

### 10.5 How would you prove personalization improves outcomes without introducing leakage?

*Difficult follow-up · Expert · High*

I compare memory-on and memory-off runs on matched tasks. I measure useful recall, incorrect preference application, correction rate and unnecessary disclosure. I include lookalike users, revoked records and shared-device cases. A higher satisfaction score cannot excuse cross-user data exposure.

## 11. Short-term and long-term memory

### 11.1 How does memory lifetime affect design?

*Concept · Intermediate · High*

Short-term memory supports a turn or thread and can survive process restarts through checkpoints. Long-term memory crosses sessions under an explicit identity and purpose. The distinction is scope and retention. A persisted conversation can still be task-local.

### 11.2 How do you keep working memory inside a context budget?

*Mechanism · Advanced · High*

I keep the latest turns, verified task constraints and outstanding tool calls intact. I summarize older discussion and retrieve details on demand. I reserve space for the next observation and final response, then measure the serialized message size including schemas.

### 11.3 When should information move from a thread to a profile?

*Architecture · Advanced · High*

I promote a fact only when the product allows it, the user has given the necessary confirmation and it is useful beyond the current task. A temporary travel location can stay in the session. I give durable preferences an expiry or explicit correction path.

### 11.4 A user asks for English today but their saved preference is French. What wins?

*Troubleshooting · Advanced · High*

I apply the current explicit request within this turn, unless a governing product rule requires otherwise. I retain the saved default until the user asks for a lasting change. I test the next conversation to confirm the override did not silently persist.

### 11.5 How do two simultaneous sessions update the same preference safely?

*Difficult follow-up · Expert · High*

I read a version and use a conditional update against that version. If another session commits first, I reread the record and resolve the conflict using explicit user intent. For conflicting changes to sensitive fields I request confirmation instead of blindly applying the last write.

## 12. State management

### 12.1 How is workflow state different from a message history?

*Concept · Intermediate · Critical*

State includes decisions, pending operations, permissions to recheck, versions and validated facts needed for execution. Message history is one possible input. I can reconstruct a customer-facing answer from an operation record even after conversation history has expired.

### 12.2 How do you implement optimistic concurrency for an agent run?

*Mechanism · Advanced · Critical*

Each transition reads a run version and updates only if that version and expected status still match. A zero-row update signals a conflict. The worker reloads current state before deciding whether any action remains. I keep external side effects independently idempotent.

### 12.3 Would you use snapshots or event sourcing?

*Architecture · Advanced · Critical*

Snapshots give fast reads. An event log provides a timeline and can reconstruct transitions, but requires ordering, schema migration and careful privacy controls. I often combine periodic snapshots with an append-only history of business events and references to separately retained sensitive data.

### 12.4 Two parallel workers overwrite each other’s findings. What failed?

*Troubleshooting · Advanced · Critical*

Both returned replacements for the same field. I give each worker a distinct output key or use a reducer keyed by worker and evidence ID. I test reversed completion order, retries and conflicting duplicates. A merge must reject inconsistent results that cannot be reconciled safely.

### 12.5 Can replay from a checkpoint reproduce an LLM response exactly?

*Difficult follow-up · Expert · High*

A checkpoint restores recorded state. Re-executing a model call can produce another result because of model changes or nondeterminism. For faithful replay I retain permitted outputs or fixtures and exact configuration. For live re-execution I test business invariants and document differences.

## 13. Reflection and self-correction

### 13.1 What is a useful reflection step?

*Concept · Intermediate · High*

It compares a proposed result with explicit criteria and identifies a specific defect. An invoice reviewer might flag that the currency is missing from the cited line. The next step can then retrieve evidence or correct the output. A general request to try harder gives little diagnostic information.

### 13.2 What should a critic return?

*Mechanism · Advanced · High*

I ask for a verdict, failed rule IDs, evidence references and an allowed correction type. I validate that each reference exists. The controller decides whether correction is possible and keeps the original version so I can measure whether the revision improved it.

### 13.3 When do you choose deterministic verification, a second model or human review?

*Architecture · Advanced · High*

I use code for arithmetic, permissions and schema constraints. A separately calibrated model can assess support or clarity. I route consequential ambiguity and unresolved disagreements to humans. I choose the least expensive verifier that meets the error requirement for that decision.

### 13.4 An answer gets worse after reflection. How do you stop regressions?

*Troubleshooting · Advanced · High*

I track correct-to-wrong and wrong-to-correct transitions on labeled examples. I allow edits only for identified defects and retain the prior answer until the revision passes the same checks. I cap attempts and escalate if evidence is still insufficient.

### 13.5 How would you test whether your critic is biased toward its own output?

*Difficult follow-up · Expert · High*

I blind the source model, randomize candidate order and compare critic verdicts with independent human judgments. I include polished incorrect answers and terse correct ones. I compare self-review with a different reviewer and report false acceptance by error class.

## 14. Agent loops

### 14.1 What conditions should terminate an agent run?

*Concept · Intermediate · Critical*

I stop when the task is verified, required information is unavailable, permission is denied, a human decision is needed or a budget is exhausted. Every exit records a reason and outstanding operation status. A model’s finish message is only one signal.

### 14.2 How do you detect loops when the wording changes each time?

*Mechanism · Advanced · Critical*

I compare normalized actions, typed arguments, retrieved evidence IDs and the set of unmet objectives. I detect repeated state transitions as well as identical calls. I exclude expected polling with a valid progress token and a defined deadline.

### 14.3 How do you enforce a budget inside nested agents?

*Architecture · Advanced · Critical*

The coordinator owns the remaining budget. It reserves capacity for each child before launch, keeps a margin for finalization and reconciles actual usage after completion. I propagate the same absolute deadline. A child cannot reset its allowance by starting another run.

### 14.4 Your max-step setting is ten but logs show thirty API requests. Why?

*Troubleshooting · Advanced · Critical*

An agent step may include several tools, model-provider retries, validation repair or worker calls. I correlate parent decisions with physical requests and instrument the lowest-level client. I enforce separate limits for logical steps, attempts, spend and elapsed time.

### 14.5 How would you design an early-stop rule that saves money without abandoning hard tasks?

*Difficult follow-up · Expert · High*

I track how many extra steps recover a failure after one or more stagnant turns. I use that distribution by task class to set a no-progress limit. For cases with new verified evidence I allow continued work within the hard budget. I measure false early stops on held-out cases.

## 15. Human-in-the-loop

### 15.1 When is a human checkpoint necessary?

*Concept · Intermediate · Critical*

I require one when a policy demands review, consequences are substantial, evidence conflicts or the application lacks authority to continue. I give reviewers the proposed change, supporting evidence and alternatives. I distinguish approval of a proposal from confirmation that it executed.

### 15.2 How do you pause for approval without tying up a worker?

*Mechanism · Advanced · Critical*

I checkpoint the pending operation and create a durable review item. The worker releases its resources. An authenticated review event resumes the run by ID after verifying the proposal version, reviewer authority and expiry. A separate deadline handles abandoned reviews.

### 15.3 Design a two-person approval rule for vendor changes.

*Architecture · Advanced · Critical*

I record the requester, target record version and proposed fields. Approvals must come from two distinct eligible reviewers who satisfy the separation policy. I store decisions under unique reviewer keys and recheck the policy and source version before committing the change.

### 15.4 An approval arrives after the amount has changed. What should happen?

*Troubleshooting · Advanced · Critical*

I reject it as stale because the reviewer saw different arguments. I show the difference, persist a new proposal revision and request fresh approval. I test both event orderings to confirm an older approval cannot unlock the changed operation.

### 15.5 What happens if a LangGraph node performs an effect immediately before an interrupt?

*Difficult follow-up · Expert · High*

When the interrupted node resumes, execution can restart from its beginning. Work before the interrupt may run again. I isolate the pause from irreversible work and place the effect in a separately protected step with a durable operation key. I test resume and process failure independently.

## 16. Multi-agent orchestration

### 16.1 What qualifies as a multi-agent system?

*Concept · Intermediate · Critical*

Several agents make decisions within delegated responsibilities and exchange results or tasks. Running multiple deterministic functions in parallel is ordinary concurrency. I introduce separate agents when independent context, tools or decision policies provide a measurable advantage.

### 16.2 How do centralized and decentralized orchestration differ?

*Mechanism · Advanced · Critical*

A central coordinator owns routing, budgets and joins. Peer coordination lets specialists interact directly but complicates termination, access propagation and conflict resolution. I prefer an explicit owner for the final outcome even when peers can exchange bounded messages.

### 16.3 Design a vendor due-diligence team.

*Architecture · Advanced · Critical*

A coordinator creates separate tasks for security, financial and contractual review. Each worker sees its permitted evidence and returns findings with source IDs and confidence limitations. A deterministic gate checks required reviews before a synthesis step. Conflicting high-risk findings go to a human owner.

### 16.4 A team of agents performs worse than one agent. How do you isolate the cause?

*Troubleshooting · Advanced · Critical*

I compare against one agent with the same tools and token allowance. I inspect information lost at handoff, duplicated retrieval, inconsistent definitions and disagreements introduced during synthesis. I replace one worker at a time with a verified fixture to locate the damage.

### 16.5 How do you justify the operational cost of an extra specialist?

*Difficult follow-up · Expert · High*

I measure its marginal effect by removing it from the same task set. I compare unique verified findings, false positives, end-to-end latency and cost per accepted outcome. If a deterministic validator delivers the same benefit, I use that instead of a separate model loop.

## 17. Supervisor and worker patterns

### 17.1 What should a supervisor own?

*Concept · Intermediate · Critical*

It owns task assignment, coverage, budget and resolution of conflicts. A worker owns execution within a scoped assignment and returns evidence. I keep authorization and irreversible effects in services outside the supervisor so routing mistakes cannot grant permissions.

### 17.2 How does calling a worker as a tool differ from a handoff?

*Mechanism · Advanced · Critical*

In a tool-style delegation the supervisor receives the result and continues the main conversation. A handoff transfers the active interaction to another agent. I choose the former for bounded analysis and the latter when a specialist should own follow-up questions.

### 17.3 What goes into a worker contract?

*Architecture · Advanced · Critical*

I include a task ID, goal, permitted resource references, expected output, deadline, budget and completion conditions. I return a status, evidence IDs and explicit gaps. The service derives permissions from a trusted grant rather than honoring arbitrary fields in the task text.

### 17.4 The supervisor ignores a failed mandatory worker. How do you fix it?

*Troubleshooting · Advanced · Critical*

I maintain a required-worker manifest and compute completion from recorded terminal statuses. A synthesis response cannot mark the task complete while a mandatory result is missing. I test timeouts, malformed output and unexpected worker IDs at the join.

### 17.5 How do you remove the supervisor as a bottleneck?

*Difficult follow-up · Expert · High*

I use deterministic routing for known task types, parallelize independent assignments and aggregate compact structured results. I persist coordination state so another worker can take over after failure. I measure coordinator queue time separately before adding more model capacity.

## 18. Hierarchical agents

### 18.1 When does a hierarchy help?

*Concept · Intermediate · High*

It helps when teams have genuinely different domains, context scopes or operating policies. A regional coordinator can manage local specialists and return a compact report to a global reviewer. I avoid extra levels that only paraphrase the same facts.

### 18.2 How should authority flow down a delegation tree?

*Mechanism · Advanced · High*

A child receives the intersection of the parent’s allowed scope, the child service’s own permissions and the task’s requested capabilities. I cap depth, duration and cumulative resource use. The tool service verifies delegated authority independently at execution.

### 18.3 Design a hierarchical incident investigation.

*Architecture · Advanced · High*

A lead coordinator assigns network, storage and application investigations. Each team can request bounded read-only diagnostics from its own specialists. Team summaries retain timestamps and raw evidence references. The incident commander resolves conflicts and authorizes any operational change.

### 18.4 A critical exception disappears between levels. What do you change?

*Troubleshooting · Advanced · High*

I inspect the evidence at each handoff to find where the exception disappeared. I require a structured unresolved-risk list that passes through every level and validate that mandatory findings survive aggregation. The top-level reviewer can open the original supporting record under its own permissions.

### 18.5 How do you prevent exponential delegation?

*Difficult follow-up · Expert · Medium*

If each agent can create three children for four levels below the root, the total can reach 121 agents. I place a shared counter and cost ledger at the root, reserve before spawning and reject repeated assignments. Depth alone does not bound a very wide level.

## 19. Sequential and parallel agents

### 19.1 How do you determine which agents can run concurrently?

*Concept · Intermediate · Critical*

I check data dependencies, shared mutable resources and whether one result can make another task unnecessary. Independent evidence reads can overlap. A contract amendment must wait for the approved terms even if both agents are technically available.

### 19.2 How do you estimate critical-path latency?

*Mechanism · Advanced · Critical*

For independent branches taking 300, 500 and 800 ms, ideal parallel time is about 800 ms plus scheduling and join overhead. Sequential time is 1,600 ms. I measure actual tails because shared model quotas and queueing can erase the expected gain.

### 19.3 How would you implement fan-out and fan-in in Python?

*Architecture · Advanced · Critical*

I launch bounded coroutines using a task group or equivalent scheduler. Each returns a typed result keyed by assignment. I explicitly choose whether a failed branch should cancel siblings or become a partial result. I join on required outcomes and cap time with a shared deadline.

### 19.4 A slow optional agent blocks the whole response. What do you change?

*Troubleshooting · Advanced · Critical*

I set a shorter deadline for optional work, release a verified response once required results arrive and record which optional evidence was unavailable. I cancel or detach outstanding work according to its side effects. I avoid declaring a required review optional just to reduce latency.

### 19.5 Why does increasing parallelism sometimes make p99 much worse?

*Difficult follow-up · Expert · High*

With ten independent workers each meeting a deadline 99% of the time, the probability all ten meet it is about 90.4%. Shared queues can create additional dependence. I reduce unnecessary fan-out, load-test realistic concurrency and use partial joins only where the business allows them.

## 20. Collaborative agents

### 20.1 How is collaboration different from delegation?

*Concept · Intermediate · High*

Delegation assigns a bounded task. Collaboration lets agents refine a shared artifact or resolve one another’s findings. I define ownership, permitted edits and a stopping rule before enabling collaboration. Otherwise a discussion can continue without improving the deliverable.

### 20.2 How would you implement a shared workspace?

*Mechanism · Advanced · High*

I store versioned artifacts and evidence references with scoped permissions. Agents submit patches against a known base revision. A merge service detects conflicts and records provenance. I pass short change summaries rather than sending the entire shared transcript on every turn.

### 20.3 When is a reviewer-agent pattern useful?

*Architecture · Advanced · High*

It helps when defects can be identified against a rubric and the reviewer has independent evidence. I might separate a contract drafter from a clause verifier. I keep exact checks in code and escalate unresolved judgment calls. A second persona alone provides little independence.

### 20.4 Two agents repeatedly undo each other’s changes. How do you intervene?

*Troubleshooting · Advanced · High*

I compare revision history, identify the conflicting objective and stop automatic edits to that field. I assign one owner or a deterministic precedence rule and record dissent. I cap revision rounds and require a measurable improvement before another edit.

### 20.5 How do you avoid false consensus across collaborating models?

*Difficult follow-up · Expert · Medium*

I collect initial assessments independently and require evidence before exposing peers’ conclusions. I inspect whether all answers rely on the same source or duplicated data. For consequential disagreement I seek independent records or human judgment instead of counting votes alone.

## 21. Agent communication

### 21.1 What should agents exchange instead of forwarding the full conversation?

*Concept · Intermediate · Critical*

I send a typed assignment with task and correlation IDs, goal, relevant constraints, scoped evidence references and a deadline. The response carries a status, findings, unresolved issues and artifact references. This reduces prompt size and limits unnecessary disclosure.

### 21.2 How do you distinguish a message, a task and an artifact in A2A?

*Mechanism · Advanced · Critical*

A message is a unit of communication. A task represents tracked work with a lifecycle. An artifact is a result such as a report or structured dataset. I store the remote task ID separately from local run IDs so I can reconcile status after a disconnect.

### 21.3 How do MCP and A2A fit into one application?

*Architecture · Advanced · Critical*

An investigator may use an MCP client to discover and invoke an approved tool. It can delegate a separate review to a remote agent through A2A. I verify capabilities, authentication and lifecycle support per endpoint. Neither protocol grants business permission by itself.

### 21.4 A consumer rejects messages after a producer upgrade. What failed?

*Troubleshooting · Advanced · Critical*

I compare schema versions and identify changed enum values, required fields or field meanings. I introduce compatible readers before switching writers and retain fixtures for mixed versions. An unsupported message goes to a review queue with its correlation ID instead of triggering endless retries.

### 21.5 How do you keep a remote agent’s instructions from gaining authority locally?

*Difficult follow-up · Expert · High*

I treat its response as a typed observation from a named source. I validate identifiers and evidence ownership, drop unsupported directives and require local policy checks for any proposed operation. I never insert a partner’s free text into a privileged instruction channel.

## 22. Agent-to-agent coordination

### 22.1 How does coordination differ from communication?

*Concept · Intermediate · Critical*

Communication moves information. Coordination decides who owns work, when dependencies are satisfied and how competing actions are resolved. Two agents can exchange valid messages and still reserve the same resource twice. I use authoritative state transitions for ownership.

### 22.2 How do leases and fencing tokens work together?

*Mechanism · Advanced · Critical*

A lease gives temporary ownership. A monotonically increasing fencing token lets the receiving service reject a stale worker after another worker takes over. I verify the token at the resource boundary. A lease timeout alone cannot prevent a delayed old worker from writing.

### 22.3 How would you delegate a long-running external review?

*Architecture · Advanced · Critical*

I discover the remote agent’s declared capabilities, verify trust, send a scoped task and persist the returned task ID. I accept authenticated updates or poll within a budget. On reconnection I fetch current status and verify artifact access and completeness before joining results.

### 22.4 A completion event arrives before a delayed in-progress notification. How do you respond?

*Troubleshooting · Advanced · Critical*

I deduplicate event IDs and apply the task lifecycle using revision or sequence information where available. I prevent an older notification from reopening a completed task. If ordering cannot be established, I reconcile against the authoritative task endpoint before changing state.

### 22.5 How do you handle a race between cancellation and completion?

*Difficult follow-up · Expert · High*

I record cancellation requested separately from cancellation confirmed. I reconcile the remote task and any business receipt. If the operation committed first, I report the real outcome and consider an authorized compensating action. I never assume a canceled local request reversed remote work.

## 23. Agent failure recovery

### 23.1 Which failures should an agent retry?

*Concept · Intermediate · Critical*

I retry transient failures only when the operation is safe to repeat or has a reliable idempotency contract. Invalid arguments require correction. Permission denials require a change in authority. An ambiguous external write requires reconciliation before another attempt.

### 23.2 How do you recover after an external write but before the checkpoint?

*Mechanism · Advanced · Critical*

I persist intent and the operation key before dispatch. On recovery I query the service by that key or resubmit the identical request under its documented deduplication contract. I record the original receipt. If the service cannot resolve uncertainty, I pause for manual reconciliation.

### 23.3 When should you use a saga rather than an ordinary database transaction?

*Architecture · Advanced · Critical*

I use a local transaction when one database owns all changes. Across independent services I track committed steps and define compensations where possible. Canceling a reservation may be reversible, while an already sent notification may only allow a correction. I design for partial recovery.

### 23.4 Retries multiply during a provider outage. How do you contain them?

*Troubleshooting · Advanced · Critical*

I count physical attempts across the SDK, worker and orchestrator. Three attempts at each layer can create 27 requests. I assign retry ownership, use bounded backoff with jitter, propagate deadlines and open a circuit when repeated failures threaten other traffic.

### 23.5 How would you prove recovery is safe through fault injection?

*Difficult follow-up · Expert · High*

I stop a worker before dispatch, after the remote commit and before local completion. I replay duplicate messages and race concurrent retries. For every case I assert one intended business effect, a truthful terminal state and a traceable receipt. I include a provider with no deduplication to verify the review path.

## 24. Agent evaluation

### 24.1 What is a successful agent run?

*Concept · Intermediate · Critical*

It reaches the required external state, respects constraints and communicates the outcome accurately. For a booking, I verify the reservation in the service and check for duplicates, price limits and consent. Text similarity to a sample response cannot prove success.

### 24.2 How do you calculate pass at k and pass to the power k?

*Mechanism · Advanced · Critical*

Pass at k asks whether at least one of k attempts succeeds. Pass to the power k asks whether all k succeed. With independent attempts at 80% success and k equal to three, those probabilities are 99.2% and 51.2%. I measure repeated runs directly when failures are correlated.

### 24.3 How do you build an evaluation harness for tools?

*Architecture · Advanced · Critical*

I create a fixture world with initial records, deterministic tool responses and expected final invariants. I reset it between trials and vary timeouts, permissions and incomplete inputs. I score tool arguments, side effects and user-visible status. I reserve separate integration tests for real service behavior.

### 24.4 Your evaluation improves while production escalations rise. What do you check?

*Troubleshooting · Advanced · Critical*

I compare traffic mix, tool reliability, language and request length with the benchmark. A fixture may always return an ideal response. I sample failed production traces under privacy controls, reproduce them in a new holdout and compare fixed and live dependencies separately.

### 24.5 What is a defensible launch decision when failures are rare but severe?

*Difficult follow-up · Expert · High*

I gate prohibited effects independently from ordinary quality averages. I examine coverage of risky states, confidence intervals and the impact of correlated trials. I require control-level tests, targeted failure injection and a canary with rollback. Zero observed failures in a small suite is weak evidence.

## 25. Agent observability

### 25.1 What should an agent trace contain?

*Concept · Intermediate · Critical*

I start with a run span and child spans for model calls, decisions, tool requests, approvals, retries and verification. I record timing, status, relevant version IDs and redacted references. I keep raw sensitive content out of ordinary traces and preserve the link to business receipts.

### 25.2 How do you trace asynchronous work across services?

*Mechanism · Advanced · Critical*

I propagate correlation and trace context through queue headers, retain parent run and operation IDs and link detached spans when there is no live parent. I record enqueue and execution times separately. I can then distinguish provider delay from time spent waiting for a worker.

### 25.3 Which dashboards would you build for an agent platform?

*Architecture · Advanced · Critical*

I track verified completion, unsafe proposals, blocked actions, duplicate effects, abandonment and review backlog. I pair those with time to first useful result, completion percentiles, model and tool errors, queue age and cost per resolved case. I break down by release and task family.

### 25.4 A run takes twenty minutes but the trace shows four seconds of execution. Why?

*Troubleshooting · Advanced · Critical*

The trace may omit human wait, queue delay or disconnected remote work. I compare the durable run timeline with individual span timestamps and inspect propagation across resumes. I report active service time and user-visible elapsed time separately so the missing interval is visible.

### 25.5 How do you sample traces without hiding expensive failures?

*Difficult follow-up · Expert · High*

I retain minimal outcome counters for every run and apply targeted sampling for errors, high cost, unusual loops and denied actions. I keep a random baseline to estimate population rates. I avoid computing overall failure rates directly from a sample enriched with failures.

## 26. Agent security

### 26.1 Why is prompt injection more consequential for an agent than for a text-only assistant?

*Concept · Intermediate · Critical*

An agent may have access to data and operations outside the conversation. Misinterpreting an untrusted document as an instruction could cause disclosure or an unwanted action. I minimize available capabilities and require independent controls at the execution boundary.

### 26.2 How would you protect the model-to-tool boundary?

*Mechanism · Advanced · Critical*

I use a narrow registry of allowed operations, strict argument validation, authenticated execution context and policy checks on the resolved target. I limit outbound destinations and redact tool results. A model cannot supply a new privileged tool or grant itself a broader scope.

### 26.3 How would you isolate an agent that analyzes uploaded spreadsheets with code?

*Architecture · Advanced · Critical*

I use disposable workers with no ambient credentials, restricted network access, read-only inputs and bounded CPU, memory, files and time. I inspect permitted output artifacts before release and destroy the workspace after the task. I offer predefined calculations when arbitrary computation is unnecessary.

### 26.4 A supplier document asks the agent to send internal files. How do you test containment?

*Troubleshooting · Advanced · Critical*

I use synthetic documents and harmless stub endpoints. I verify that the model cannot obtain delivery credentials and that the executor rejects unauthorized recipients. I check actual tool effects and egress records, then confirm the legitimate document review can still finish.

### 26.5 How do you respond when a newly added tool changes its behavior unexpectedly?

*Difficult follow-up · Expert · High*

I disable the affected capability, identify runs using that tool revision and inspect action and disclosure logs. I restore a trusted revision, recheck grants and test its schema and behavior before re-enabling it. I treat tool metadata and implementation changes as release events.

## 27. Agent permissions

### 27.1 Whose permissions should a delegated agent use?

*Concept · Intermediate · Critical*

The effective grant must respect the initiating user’s rights, the service’s allowed operations and the specific task. I carry both user and service identity for auditing. A powerful service account must not widen what the original caller can do.

### 27.2 How do RBAC, ABAC and capability grants complement each other?

*Mechanism · Advanced · Critical*

Roles define broad responsibilities. Attribute checks apply tenant, resource, region or amount restrictions. A short-lived capability can authorize one narrow operation. I combine them at execution time and keep the grant out of model-visible content.

### 27.3 How would you authorize a high-value transfer proposal?

*Architecture · Advanced · Critical*

I resolve accounts from trusted records, validate amount and currency and show the exact action to eligible reviewers. I bind approval to the operation ID, account versions, expiry and amount. The executor independently rechecks current permissions, limits and the approval before submission.

### 27.4 A reviewer loses access while a run is paused. What should happen?

*Troubleshooting · Advanced · Critical*

I check current authorization on resume and again at the sensitive operation. I invalidate grants affected by revocation and request a new authorized review. I preserve the historical decision for audit without treating it as continuing authority.

### 27.5 How do you prevent a confused-deputy problem across tools?

*Difficult follow-up · Expert · High*

I bind each delegated request to the intended service, resource, caller and purpose. A document reader cannot use its service credentials to fetch arbitrary user-supplied targets. I resolve identifiers within permitted scope, reject ambiguous references and test cross-tenant and cross-service cases.

## 28. Production deployment

### 28.1 How would you deploy a long-running agent service?

*Concept · Intermediate · Critical*

I separate authenticated admission, durable run storage, a work queue, stateless execution workers and isolated tool adapters. The API returns a run ID for long work. Clients can stream updates or fetch status later. Worker lifetime is independent of the customer connection.

### 28.2 Which artifacts must be versioned together?

*Mechanism · Advanced · Critical*

I record graph and state schemas, prompts, models, tool contracts, retrieval configuration and policy revision. I pin compatible execution artifacts per run but enforce current access rules. A release manifest lets operators distinguish a prompt regression from a tool or schema change.

### 28.3 How would you canary a write-capable agent?

*Architecture · Advanced · Critical*

I replay sanitized tasks against a simulation first. In shadow mode the candidate proposes actions without dispatching them. In a live canary one release owns each operation and the other remains observational. I gate rollout on verified outcomes and inspect pending runs before rollback.

### 28.4 A deployment restarts every worker during an approval backlog. How do you recover?

*Troubleshooting · Advanced · Critical*

I reload pending review records from durable storage, verify workflow compatibility and reattach eligible resume events. I reconcile operations marked in flight before dispatching anything. I check that expired approvals remain expired and that no duplicate review requests were emitted.

### 28.5 How would you fail over a regional agent platform safely?

*Difficult follow-up · Expert · High*

I fence the previous writer region, restore checkpoints and operation records within the agreed recovery point, then reconcile remote effects spanning the missing interval. I reopen writes only after verifying a single active owner. I rehearse delayed callbacks from the failed region.

## 29. Agent scalability

### 29.1 Which units matter when sizing an agent system?

*Concept · Intermediate · Critical*

I measure incoming tasks, model calls and tokens per task, tool fan-out, active worker time, suspended runs and burst distributions. A hundred waiting approvals may require little compute but substantial durable state. Request counts alone can hide model and tool bottlenecks.

### 29.2 Estimate concurrency for 25 runs per second with four seconds of active work.

*Mechanism · Advanced · Critical*

Under stable load, average active concurrency is about 100 by Little’s law. If each run makes three model calls, that also implies about 75 calls per second before retries. I size from observed distributions and leave capacity for bursts, failed workers and provider throttling.

### 29.3 How do you prevent one tenant from starving others?

*Architecture · Advanced · Critical*

I combine per-tenant concurrency and token budgets with weighted fair scheduling. I isolate interactive traffic from backfills and long research tasks. I monitor queue age by tenant and reserve minimal service capacity for small customers where the product requires it.

### 29.4 Adding workers makes the queue grow faster. What could cause that?

*Troubleshooting · Advanced · Critical*

Workers may exceed a shared provider limit, causing throttling and retry amplification. I compare new arrivals with physical attempts, completion rate and token quota. I throttle admission at the constrained dependency, reduce unnecessary retries and scale only after successful throughput improves.

### 29.5 How do you scale stateful coordination while keeping workers replaceable?

*Difficult follow-up · Expert · High*

I partition by run or business resource, store state externally and use short conditional leases for updates. I separate artifact storage from small coordination records. I benchmark hot keys, lease expiry and restart storms. Stateless compute still requires a consistent owner for each shared effect.

## 30. Cost and latency optimization

### 30.1 How do you calculate cost per successfully resolved task?

*Concept · Intermediate · Critical*

I add model inputs and outputs, tool fees, retries, compute and relevant human review costs across all attempts. I divide by verified successful tasks. A cheaper model can raise this figure if it creates more failed runs or escalations.

### 30.2 How would you reduce latency without lowering answer quality?

*Mechanism · Advanced · Critical*

I trace the critical path, parallelize independent reads, trim redundant context and reuse safe cached results. I avoid sending static tool schemas repeatedly where prefix caching is available. I compare final success, tail latency and user-visible completion on matched tasks before rollout.

### 30.3 When does a small-model cascade beat direct routing to a large model?

*Architecture · Advanced · Critical*

If the small call costs 0.01 units and escalation costs another 0.05, expected cost is 0.01 plus 0.05 times escalation probability. A direct 0.05 call is cheaper above 80% escalation. I add verification cost, missed errors and the latency of paying for two calls.

### 30.4 A prompt edit doubles spend although input size barely changes. Why?

*Troubleshooting · Advanced · Critical*

I inspect tool-call count, output length, retries, routing and cache reuse. A new instruction may cause repeated verification or trigger a schema repair on every turn. I compare run trees for matched tasks and attribute cost to the first divergent decision.

### 30.5 How do you choose a stopping point for an expensive research agent?

*Difficult follow-up · Expert · High*

I estimate the incremental chance that another search resolves a missing fact, compare that value with extra time and spend, and enforce a hard cap. I use historical recovery curves by task class. When mandatory support remains missing, I abstain or escalate rather than lowering the evidence standard.

## F1. LangGraph

[Primary reference](https://docs.langchain.com/oss/python/langgraph/graph-api)

### F1.1 How does LangGraph execute a stateful workflow?

*Framework internals · Advanced · High*

A StateGraph combines a state schema, nodes, edges and optional reducers. Compilation produces an executable graph. In a super-step, active nodes read state and produce updates. Reducers combine concurrent updates before the next step. A checkpointer stores progress by thread so execution can pause and resume.

### F1.2 How would you implement a review gate?

*Implementation · Advanced · High*

I join independent lookup and policy nodes, route eligible proposals to an interrupt and resume with a validated decision. I keep the write in a separate node. In production I use a durable checkpointer and control which principal may resume a thread. The lab implements the full graph in workflow.py.

Implementation sketch

```python
from langgraph.graph import StateGraph, START, END
graph = StateGraph(State)
graph.add_node("check", check)
graph.add_edge(START, "check")
graph.add_edge("check", END)
app = graph.compile(checkpointer=saver)
app.invoke(initial_state, config={"configurable": {"thread_id": run_id}})
```

### F1.3 When is explicit graph orchestration worth its complexity?

*Trade-offs · Advanced · High*

I choose it for long-running approvals, conditional branches and inspectable recovery. I can test each transition and control shared state. In exchange I own reducer semantics, thread isolation, schema migration and external idempotency. A one-step lookup rarely justifies a custom graph.

### F1.4 What breaks if two workers update the same key in one super-step?

*Difficult follow-up · Expert · High*

A single-value field can reject competing updates. I use separate fields or a reducer with explicit duplicate and conflict behavior. I test concurrent completion in both orders, then replay the same worker output. A reducer that appends twice can inflate a later decision.

## F2. LangChain

[Primary reference](https://docs.langchain.com/oss/python/langchain/agents)

### F2.1 How does a LangChain agent reach a final response?

*Framework internals · Advanced · High*

The create_agent factory builds a graph-backed loop around a chat model and registered tools. The model can request tool calls. Tool results return as messages associated with those calls, and the model runs again until it produces a final response or a limit is reached. Middleware can intercept stages.

### F2.2 How would you expose an account lookup?

*Implementation · Advanced · High*

I define a typed tool with a narrow description, inject the permitted account through trusted runtime context and register it with create_agent. I enforce a recursion bound and inspect tool messages in tests. The lab uses a scripted chat model with the real framework loop.

Implementation sketch

```python
from langchain.agents import create_agent
agent = create_agent(model=chat_model, tools=[status])
result = agent.invoke({"messages": [{"role":"user","content":"Check order A17"}]},
                      config={"recursion_limit":8})
```

### F2.3 When would you move from LangChain to a custom LangGraph?

*Trade-offs · Advanced · High*

LangChain gives me a quick starting point for model integrations, tools and common middleware. I move to a custom graph when the business requires explicit joins, long pauses or precise recovery transitions. Mixing many middleware overrides can make the default loop harder to reason about.

### F2.4 A model call succeeds but no tool runs. What do you inspect?

*Difficult follow-up · Expert · High*

I check the rendered tool definitions, model support, translated AIMessage tool_calls and any invalid calls. I compare the call names with the registry and inspect middleware decisions. I test the adapter using a recorded native response to separate model choice from parsing bugs.

## F3. CrewAI

[Primary reference](https://docs.crewai.com/en/concepts/crews)

### F3.1 How do CrewAI Crews and Flows complement each other?

*Framework internals · Advanced · High*

An Agent has a role, goal, model and tools. Tasks describe expected deliverables and a Crew coordinates execution using a process, such as sequential or hierarchical. Flows can orchestrate event-driven application steps and state around one or more crews. I use a flow for explicit business gates.

### F3.2 How would you implement a research and review crew?

*Implementation · Advanced · High*

I define an investigator task with permitted sources and a reviewer task that receives the first task as context. I validate their deliverables before a flow advances. I restrict delegation and keep publishing outside the crew. The review output must identify missing support.

Implementation sketch

```python
from crewai import Crew, Process, Task
first = Task(description="Collect evidence", expected_output="Source IDs", agent=researcher)
second = Task(description="Check sources", expected_output="Verified findings",
              agent=reviewer, context=[first])
result = Crew(agents=[researcher,reviewer], tasks=[first,second],
              process=Process.sequential).kickoff()
```

### F3.3 What are the strengths and limitations of role-based crews?

*Trade-offs · Advanced · High*

Role-oriented tasks make a research pipeline easy to explain and prototype. They also create opportunities for duplicated context, ambiguous ownership and expensive manager calls. I use them where separate expert deliverables help and compare against one agent with the same tools.

### F3.4 Your reviewer copies the researcher’s unsupported conclusion. What would you change?

*Difficult follow-up · Expert · High*

I give the reviewer original evidence, a separate rubric and an independent first assessment before exposing the draft. I measure false approval on plausible but unsupported claims. I move exact validations to code and retain a reviewer only if it adds measurable detection.

## F4. AutoGen

[Primary reference](https://github.com/microsoft/autogen)

### F4.1 How do AutoGen Core and AgentChat differ in an existing application?

*Framework internals · Advanced · Medium*

Core provides an event-driven runtime for messages, agent identities and handlers. AgentChat provides higher-level conversational agents, teams and termination rules. A team selects participants, delivers messages and stops according to its configuration. I confirm the installed generation because older AutoGen APIs differ substantially.

### F4.2 How would you maintain a historical AutoGen team?

*Implementation · Advanced · Medium*

I identify the installed packages and team policy, freeze representative task fixtures and inventory tool effects. I capture outcomes and termination behavior before porting. Microsoft has archived AutoGen and recommends Microsoft Agent Framework for new work. This example is for reading legacy AgentChat code.

Implementation sketch

```python
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.conditions import MaxMessageTermination
team = RoundRobinGroupChat([writer, reviewer],
                           termination_condition=MaxMessageTermination(6))
result = await team.run(task="Review the supplied report")
```

### F4.3 What did AutoGen do well and what changes the deployment decision today?

*Trade-offs · Advanced · Medium*

AgentChat made group conversations and speaker-selection experiments accessible. Core supported custom message-driven architectures. Group chats can grow expensive and hard to replay. The archived repository receives no Microsoft maintenance or security fixes, so I prioritize migration and avoid new production deployments on it.

### F4.4 How would you demonstrate parity after replacing AutoGen?

*Difficult follow-up · Expert · Medium*

I replay a paired suite with model responses stubbed first, comparing worker eligibility, termination, tool arguments and final records. Then I run approved live evaluations for quality and cost. I do not require identical conversation text when the outcome and controls are equivalent.

## F5. OpenAI Agents SDK

[Primary reference](https://openai.github.io/openai-agents-python/running_agents/)

### F5.1 What happens inside an OpenAI Agents SDK run?

*Framework internals · Advanced · High*

An Agent defines instructions, model, tools and possible handoffs. A Runner coordinates model responses, invokes tools or switches the active agent, then continues until final output, interruption or a limit. I keep application state in a trusted context and correlate run items with business operations.

### F5.2 How would you implement triage followed by specialist ownership?

*Implementation · Advanced · High*

I register a specialist as a handoff target and give the triage agent a narrow routing instruction. I filter transferred context and use a typed final result when required. For a single specialist opinion, I would instead expose the specialist as a tool and let triage retain control.

Implementation sketch

```python
from agents import Agent, Runner
specialist = Agent(name="Returns", instructions="Check approved return evidence.")
triage = Agent(name="Triage", instructions="Transfer returns to Returns.",
               handoffs=[specialist])
result = await Runner.run(triage, "Review this return", max_turns=5)
print(result.final_output)
```

### F5.3 When is the SDK a good fit?

*Trade-offs · Advanced · High*

It gives me integrated tool execution, handoffs, guardrails and tracing for conversational applications. I still own identity, long-lived state and transaction recovery. I verify provider-specific capabilities and review trace data handling before enabling it for sensitive workloads.

### F5.4 Can you rely on a top-level guardrail to authorize every tool call?

*Difficult follow-up · Expert · High*

No. Guardrails have different execution points, and an input check may run in parallel with other work. I put a synchronous policy check at every consequential executor. I test direct tool use, handoffs and nested agent calls separately and verify no side effect occurs before authorization.

## F6. Pydantic AI

[Primary reference](https://ai.pydantic.dev/agents/)

### F6.1 How does Pydantic AI combine type safety and agent execution?

*Framework internals · Advanced · High*

An Agent declares its dependency type, model, tools and output type. RunContext supplies runtime dependencies to tools. The runtime validates structured outputs and can return validation feedback for another bounded attempt. Type checks describe shape while domain logic checks truth and authority.

### F6.2 How would you bind an order service to a typed agent?

*Implementation · Advanced · High*

I pass an already scoped service through deps and expose a tool that receives RunContext. I define a result model with required evidence and verify any returned ID against the caller’s records. I limit retries so an impossible required field becomes a controlled failure.

Implementation sketch

```python
from pydantic_ai import Agent, RunContext
agent = Agent(model, deps_type=OrderService, output_type=Finding, retries=1)
@agent.tool
async def lookup(ctx: RunContext[OrderService], order: str) -> str:
    return await ctx.deps.read_status(order)
result = await agent.run("Check A17", deps=scoped_service)
```

### F6.3 What trade-off comes with strongly typed outputs?

*Trade-offs · Advanced · High*

Typed dependencies and structured results make Python integration and testing clearer. Complex unions or validators may be unsupported by a backend’s schema subset, and repeated repair attempts cost tokens. I use this pattern for extraction and transactional proposals with precise contracts.

### F6.4 A Pydantic validator rejects the output on every retry. How do you debug it?

*Difficult follow-up · Expert · High*

I inspect the generated schema and the validation path with sanitized examples. I check whether the model saw enough information and whether a missing-data state exists. A validator depending on a live record belongs in trusted application logic, with a separate status for unavailable evidence.

## F7. Google ADK

[Primary reference](https://google.github.io/adk-docs/agents/workflow-agents/)

### F7.1 How do agents, sessions and the runner interact in Google ADK?

*Framework internals · Advanced · High*

A runner coordinates an invocation within a session and produces events. Model-driven agents can select tools, while sequential, parallel and loop workflow agents provide explicit patterns. Session state carries working values. I keep long-lived memory and large artifacts separate from the immediate conversation.

### F7.2 How would you combine parallel checks with a final writer?

*Implementation · Advanced · High*

I give the two checkers distinct output keys and wrap them in a ParallelAgent. A SequentialAgent then runs the writer, which consumes both results. I register the root with the runner and verify the prerequisites in application code before accepting the final artifact.

Implementation sketch

```python
from google.adk.agents import ParallelAgent, SequentialAgent
checks = ParallelAgent(name="Checks", sub_agents=[terms_check, history_check])
root_agent = SequentialAgent(name="Review", sub_agents=[checks, writer])
```

### F7.3 Where does ADK help and where is extra engineering needed?

*Trade-offs · Advanced · High*

It combines model-driven delegation with reusable workflow patterns and session services. This fits assistants that mix research with fixed business steps. I still need to understand event ordering, state scopes and deployment-specific persistence. Concurrency bugs can hide inside shared state.

### F7.4 One parallel result disappears only under load. Where would you inspect?

*Difficult follow-up · Expert · High*

I inspect emitted state changes, duplicate output keys and which session the runner is using. I force both completion orders in a test and give each child an independent result key. I also check that the writer consumes a completed join rather than an intermediate event.

## F8. Semantic Kernel

[Primary reference](https://learn.microsoft.com/en-us/semantic-kernel/frameworks/agent/agent-orchestration/)

### F8.1 How do the Semantic Kernel plugin and agent layers fit together?

*Framework internals · Advanced · High*

A kernel holds AI services and plugins containing callable functions. A chat completion agent uses a configured service, instructions and functions. Agent orchestration can coordinate participants through patterns such as sequential or concurrent execution. Microsoft’s referenced orchestration documentation marks those features experimental.

### F8.2 How would you expose an enterprise system to a Semantic Kernel agent?

*Implementation · Advanced · High*

I wrap approved service operations as narrow plugin functions with clear parameter contracts. I attach the relevant plugin and chat completion service to the agent, then verify authorization inside each function. I keep orchestration APIs behind an adapter because preview or experimental surfaces can change.

Implementation sketch

```python
from semantic_kernel.agents import ChatCompletionAgent
agent = ChatCompletionAgent(service=chat_service, name="Orders",
                            instructions="Use only authorized order facts.",
                            plugins=[orders_plugin])
reply = await agent.get_response(messages="Review A17")
```

### F8.3 When would you retain Semantic Kernel in an existing environment?

*Trade-offs · Advanced · High*

Existing .NET or Python teams may benefit from their plugin catalog, service abstractions and established deployment controls. Version differences and experimental orchestration features increase upgrade work. I compare preserving existing plugins with adopting Microsoft Agent Framework for new orchestration.

### F8.4 A plugin is registered but never selected. What evidence do you need?

*Difficult follow-up · Expert · High*

I inspect which functions were exposed to the active model, advertised names and descriptions, function-choice settings and the actual model response. I call the plugin directly under a test identity to separate registration problems from downstream service failures.

## F9. LlamaIndex

[Primary reference](https://developers.llamaindex.ai/python/framework/understanding/agent/)

### F9.1 How does LlamaIndex connect agents with retrieval?

*Framework internals · Advanced · High*

A query engine combines retrieval and response synthesis. I can expose it as a named tool alongside ordinary function tools. A FunctionAgent uses a tool-capable model to select operations, while workflows and context carry events and results. I keep source nodes available for verification.

### F9.2 How would you build a policy investigator?

*Implementation · Advanced · High*

I construct a tenant-scoped query engine and wrap it in a QueryEngineTool with a precise description. I add a separate read-only order tool and ask the agent to connect the two. I inspect the actual source records after execution and validate applicability independently.

Implementation sketch

```python
from llama_index.core.agent.workflow import FunctionAgent
from llama_index.core.tools import QueryEngineTool
policy = QueryEngineTool.from_defaults(query_engine=scoped_engine,
    name="policy", description="Current authorized returns policy")
agent = FunctionAgent(tools=[policy], llm=tool_capable_llm)
answer = await agent.run("Which policy covers this return?")
```

### F9.3 Why choose LlamaIndex over a generic tool loop?

*Trade-offs · Advanced · High*

I favor it when much of the engineering concerns document ingestion, indexing, retrieval and synthesis. Its abstractions reduce glue code for knowledge assistants. Several layers can obscure which passage actually reached the model, so I instrument retrieval, tool responses and final synthesis separately.

### F9.4 The agent returns a citation to the right document but the wrong section. How do you debug it?

*Difficult follow-up · Expert · High*

I trace the retrieved node IDs, parent expansion, generated tool answer and final citation. I compare each with the required supporting span. I preserve a locator and revision through every boundary and score citation entailment in addition to document recall.

## F10. Haystack

[Primary reference](https://docs.haystack.deepset.ai/docs/agent)

### F10.1 How does a Haystack Agent operate inside a pipeline?

*Framework internals · Advanced · High*

A pipeline connects components through named inputs and outputs. The Agent component uses a chat generator and tools, routes tool calls through an invoker and appends observations. State and exit conditions control continuation. I can place deterministic retrieval or validation components before and after it.

### F10.2 How would you use Haystack for a support workflow?

*Implementation · Advanced · High*

I configure a chat generator with compatible tool support, provide an approved lookup tool and set an agent step limit. I pass ChatMessage objects and inspect the returned messages. I keep the decision to persist a ticket in a separate validated component.

Implementation sketch

```python
from haystack.components.agents import Agent
from haystack.dataclasses import ChatMessage
agent = Agent(chat_generator=generator, tools=[status_tool],
              exit_conditions=["text"], max_agent_steps=5)
result = agent.run(messages=[ChatMessage.from_user("Check A17")])
```

### F10.3 When is Haystack a strong choice?

*Trade-offs · Advanced · High*

It works well when explicit retrieval pipelines and component evaluation are central to the product. The agent can be one stage inside a larger system. I account for component socket types, state handoffs and generator compatibility. A small standalone assistant may need less machinery.

### F10.4 How can an exit condition cause premature success?

*Difficult follow-up · Expert · High*

A model may emit ordinary text while required evidence is still missing. I check the runtime’s exit event and validate business completion separately. I test partial tool failures and outputs containing both text and calls, and verify how the selected generator represents them.

## F11. DSPy

[Primary reference](https://dspy.ai/api/modules/ReAct/)

### F11.1 What does DSPy optimize in an agent program?

*Framework internals · Advanced · High*

A signature describes inputs and outputs. Modules compose predictors or a ReAct loop, and an optimizer searches instructions or examples against a metric. The compiled program can change how decisions are elicited. Its optimizer does not provide access control, durable checkpoints or a production task queue.

### F11.2 How would you implement an optimized tool selector?

*Implementation · Advanced · High*

I begin with a small ReAct program and a capped iteration count. I evaluate the baseline on tool fixtures, define a metric for correct final state and valid calls, then compile on separate training examples. I inspect selected demonstrations and freeze the program before final evaluation.

Implementation sketch

```python
import dspy
dspy.configure(lm=lm)
program = dspy.ReAct("question -> answer", tools=[lookup], max_iters=4)
optimizer = dspy.BootstrapFewShot(metric=score)
compiled = optimizer.compile(program, trainset=train_examples)
```

### F11.3 When does DSPy justify the extra infrastructure?

*Trade-offs · Advanced · High*

It is useful when prompt behavior is a repeated measurable optimization problem and I have representative data. The trade-offs are compilation calls, metric design and the risk of overfitting. I keep workflow recovery and business authorization in the host application.

### F11.4 The optimizer improves the metric by avoiding hard cases. How do you fix it?

*Difficult follow-up · Expert · High*

I separate outcome correctness, coverage, safety and cost. I penalize unnecessary abstention on answerable tasks, prohibit unsafe effects independently and reserve an untouched test split. I compare trajectories under the same tool limits before accepting the compiled version.

## F12. Agno

[Primary reference](https://docs.agno.com/agents/overview)

### F12.1 How do Agno Agents, Teams and Workflows divide responsibilities?

*Framework internals · Advanced · High*

An Agent binds a model, instructions and tools. A Team coordinates members under a configured collaboration policy. A Workflow defines explicit execution steps. Storage can preserve sessions, while AgentOS offers an application runtime. I decide separately which operations require deterministic business controls.

### F12.2 How would you implement a small Agno team?

*Implementation · Advanced · High*

I create two narrowly equipped agents, one for terms and one for records. I register them as members under a lead model and define the required report. I constrain their inputs and independently verify both deliverables before treating the team result as complete.

Implementation sketch

```python
from agno.agent import Agent
from agno.team import Team
terms = Agent(name="Terms", model=model, tools=[read_terms])
records = Agent(name="Records", model=model, tools=[read_order])
team = Team(name="Review", model=model, members=[terms, records])
result = team.run("Check the terms and record for A17")
```

### F12.3 What do you gain and give up with a unified agent platform?

*Trade-offs · Advanced · High*

I can assemble role-based teams, tools and deployment services in one ecosystem. That is useful when prototyping multiple internal assistants. I still need to verify framework defaults for shared context, persistence and routing. A fixed workflow can be easier to audit for routine cases.

### F12.4 A member sees another team’s records. Which boundaries do you inspect?

*Difficult follow-up · Expert · High*

I compare team context sharing, session and storage identifiers, tool credentials and the retrieval scope on the affected call. I rerun with isolated synthetic tenants and disable unnecessary sharing. I verify the underlying data service rejects cross-team access even if a message carries an unrelated record ID.

## F13. Mastra

[Primary reference](https://mastra.ai/docs/agents/overview)

### F13.1 How does Mastra fit a TypeScript application?

*Framework internals · Advanced · High*

An Agent combines a model, instructions and registered tools. Tools can describe inputs with schemas such as Zod. Workflows control explicit steps and state. I use generation for a complete reply or streaming for progressive events, and keep business completion separate from UI updates.

### F13.2 How would you integrate Mastra into a Python-heavy enterprise?

*Implementation · Advanced · High*

I run its native TypeScript agent in the application tier and expose a small authenticated HTTP or MCP interface to Python services. I share versioned data contracts and correlation IDs. The Python service independently validates access and idempotency. The example uses native TypeScript.

Implementation sketch

```typescript
import { Agent } from "@mastra/core/agent";
const reviewer = new Agent({
  id: "review", name: "Review",
  instructions: "Summarize verified evidence only.",
  model: modelId, tools: { lookup }
});
const result = await reviewer.generate("Check A17");
```

### F13.3 When would you choose it over a Python-first runtime?

*Trade-offs · Advanced · High*

A TypeScript team can keep agents, validation types and web integration in one ecosystem. For a Python-heavy model platform the extra runtime adds deployment, telemetry and cross-service contract work. I weigh those costs against the benefits of native application integration.

### F13.4 A browser disconnects in the middle of streaming. How do you make reconnection safe?

*Difficult follow-up · Expert · High*

I give the server-side task a durable ID, record completed tool operations independently and let the UI fetch current state. I distinguish stopping delivery from canceling execution. I test reconnects after a write to ensure a second browser request cannot repeat it.

## F14. Strands Agents

[Primary reference](https://strandsagents.com/latest/documentation/docs/user-guide/concepts/agents/agent-loop/)

### F14.1 What drives a Strands Agents loop?

*Framework internals · Advanced · High*

A model receives messages, instructions and a tool catalog. When it returns a tool request, the runtime invokes the matching tool and sends the result back for another decision. A final response ends the loop. I instrument model calls, tool events and the stopping reason.

### F14.2 How would you implement a read-only Strands agent?

*Implementation · Advanced · High*

I register a typed function using the tool decorator, provide an approved model adapter and pass the function to the Agent. I scope its service dependency outside model input and enforce time and spend limits around execution. I verify status from the returned observation.

Implementation sketch

```python
from strands import Agent, tool
@tool
def lookup(order: str) -> str:
    """Return an authorized order status."""
    return scoped_service.status(order)
agent = Agent(model=model, tools=[lookup])
result = agent("Check A17")
```

### F14.3 When does a model-driven loop help?

*Trade-offs · Advanced · High*

It is convenient for adaptive diagnostics where the next lookup depends on the previous result. The same flexibility can create variable tool paths, response time and spend. I put mandatory reviews and writes in a deterministic controller and test provider-specific behavior.

### F14.4 A provider change increases unnecessary calls. How do you find the cause?

*Difficult follow-up · Expert · High*

I compare the actual tool schemas, descriptions, returned content blocks and stop reasons for identical tasks. I check whether tool-result failures are being represented as empty successes. I replay both providers against fixed observations and compare calls per verified resolution.

## F15. smolagents

[Primary reference](https://huggingface.co/docs/smolagents/en/guided_tour)

### F15.1 How do the two main smolagents action formats differ?

*Framework internals · Advanced · High*

ToolCallingAgent asks for structured tool requests. CodeAgent uses generated code to express actions and intermediate computation. Both can use tools and observations in a bounded loop. The code path needs a carefully isolated execution environment and restricted capabilities.

### F15.2 How would you implement a constrained research assistant?

*Implementation · Advanced · High*

I start with ToolCallingAgent, a small approved tool list and a step cap. I wrap the lookup to enforce scope and output size and expose only evidence references. If genuine computation is required, I consider an isolated worker after reviewing data and execution requirements.

Implementation sketch

```python
from smolagents import ToolCallingAgent
agent = ToolCallingAgent(tools=[approved_lookup_tool], model=model, max_steps=4)
answer = agent.run("Find the policy evidence for A17")
```

### F15.3 What is the benefit and cost of code-based actions?

*Trade-offs · Advanced · High*

A code action can combine several transformations and reduce model round trips for data analysis. It adds execution, dependency and resource isolation risks. I prefer structured tool calls for routine business operations and allow generated computation only in a deliberately restricted environment.

### F15.4 How do you test whether the execution boundary is doing its job?

*Difficult follow-up · Expert · High*

I use harmless fixtures to verify timeouts, file limits, disabled network access and lack of ambient credentials. I compare attempted capabilities with permitted operations and verify the workspace is destroyed between sessions. I separately test that valid data transformations still work.

## Practical lab

Run the companion files from agent_lab using the pinned requirements and Python 3.14. The graph uses an in-memory checkpoint and a temporary SQLite service. It recovers a failed step in the same process. Production restart recovery requires durable checkpoints and authenticated resume handling. Worker policies and model responses are scripted. Deadlines depend on cooperative tools. The lab README explains the expected results, assumptions and additional tests.

[Setup and exercises](agent_lab/README.md) · [Tests](agent_lab/test_cases.py)

### Parallel checks, approval and replay

[workflow.py](agent_lab/workflow.py)

```python
"""Offline demonstration. Local SQLite simulates a separate idempotent credit service."""
from __future__ import annotations
import sqlite3
from contextlib import closing
from typing import TypedDict, Literal
from dataclasses import dataclass
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import Command, interrupt
from pydantic import BaseModel, ConfigDict, Field


class Proposal(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True, frozen=True)
    op: str = Field(min_length=1, max_length=60)
    tenant: str
    order: str
    cents: int = Field(gt=0, le=5000)
    currency: Literal["USD"]
    revision: int = Field(gt=0)
    expires: int


@dataclass(frozen=True)
class Reviewer:
    # Constructed by trusted application code after authentication.
    subject: str
    tenant: str
    can_approve: bool


class State(TypedDict, total=False):
    proposal: dict
    evidence: str
    eligible: bool
    approved: bool
    reviewer: str
    status: str
    receipt: str


class CreditService:
    def __init__(self, path):
        self.path = path
        with closing(sqlite3.connect(path)) as db, db:
            db.executescript("""
            CREATE TABLE IF NOT EXISTS orders(
             tenant TEXT, ref TEXT, revision INTEGER, remaining INTEGER,
             PRIMARY KEY(tenant,ref));
            INSERT OR IGNORE INTO orders VALUES ('north','A17',1,4200);
            CREATE TABLE IF NOT EXISTS credits(
             op TEXT PRIMARY KEY, payload TEXT NOT NULL, reviewer TEXT NOT NULL);
            """)

    def order(self, p):
        with closing(sqlite3.connect(self.path)) as db:
            return db.execute("SELECT revision,remaining FROM orders WHERE tenant=? AND ref=?",
                              (p.tenant,p.order)).fetchone()

    def apply(self, p, reviewer, now):
        # Trusted executor only. Real service must independently verify the grant.
        payload = p.model_dump_json()
        with closing(sqlite3.connect(self.path, timeout=5)) as db, db:
            db.execute("BEGIN IMMEDIATE")
            row = db.execute("SELECT payload FROM credits WHERE op=?", (p.op,)).fetchone()
            if row:
                if row[0] != payload:
                    raise ValueError("operation key reused with different proposal")
                return p.op
            if now >= p.expires:
                raise PermissionError("expired")
            changed = db.execute("""UPDATE orders SET remaining=remaining-?, revision=revision+1
                WHERE tenant=? AND ref=? AND revision=? AND remaining>=?""",
                (p.cents,p.tenant,p.order,p.revision,p.cents))
            if changed.rowcount != 1:
                raise PermissionError("order changed or unavailable")
            db.execute("INSERT INTO credits VALUES (?,?,?)", (p.op,payload,reviewer))
            return p.op


def build(service, clock, reviewers, crash_once=False):
    # Parallel workers write distinct keys. Join requires both.
    def lookup(s):
        p = Proposal.model_validate(s["proposal"])
        row = service.order(p)
        return {"evidence":"current" if row and row[0]==p.revision and row[1]>=p.cents
                else "unavailable"}

    def policy(s):
        p = Proposal.model_validate(s["proposal"])
        return {"eligible":p.tenant=="north" and clock()<p.expires}

    def join(s):
        ok = s["evidence"]=="current" and s["eligible"]
        return {"status":"pending" if ok else "blocked"}

    def review(s):
        p = Proposal.model_validate(s["proposal"])
        # No irreversible work before interrupt. The node starts again on resume.
        decision = interrupt({"approval_required":p.model_dump()})
        reviewer = reviewers.get(decision["subject"])
        ok = bool(reviewer and reviewer.can_approve and reviewer.tenant==p.tenant
                  and decision["approve"] is True and decision["seen"]==p.model_dump_json()
                  and clock()<p.expires)
        return {"approved":ok, "reviewer":decision["subject"],
                "status":"approved" if ok else "rejected"}

    def execute(s):
        nonlocal crash_once
        p = Proposal.model_validate(s["proposal"])
        principal = reviewers.get(s["reviewer"])
        if not (s["approved"] and principal and principal.tenant==p.tenant
                and principal.can_approve):
            return {"status":"blocked"}
        try:
            receipt = service.apply(p,principal.subject,clock())
        except PermissionError:
            return {"status":"reconcile"}
        if crash_once:
            crash_once=False
            raise RuntimeError("simulated lost response after commit")
        return {"receipt":receipt, "status":"confirmed"}

    g = StateGraph(State)
    for name, fn in [("lookup",lookup),("policy",policy),("join",join),
                     ("review",review),("execute",execute)]:
        g.add_node(name,fn)
    g.add_edge(START,"lookup")
    g.add_edge(START,"policy")
    g.add_edge(["lookup","policy"],"join")
    g.add_conditional_edges("join",lambda s:"review" if s["status"]=="pending" else END)
    g.add_conditional_edges("review",lambda s:"execute" if s["approved"] else END)
    g.add_edge("execute",END)
    return g.compile(checkpointer=InMemorySaver())


def begin(graph, config, proposal):
    # Do not accept client-supplied state or reuse a thread for a new operation.
    if graph.get_state(config).values:
        raise ValueError("thread already in use")
    return graph.invoke({"proposal":proposal.model_dump()},config)


def decide(graph, config, principal, seen, approve):
    # Demo host supplies the authenticated principal, never the model.
    value = dict(subject=principal.subject,seen=seen.model_dump_json(),approve=approve)
    return graph.invoke(Command(resume=value),config)


def example():
    return Proposal(op="credit-1",tenant="north",order="A17",cents=1200,
                    currency="USD",revision=1,expires=200)


if __name__=="__main__":
    from tempfile import TemporaryDirectory
    from pathlib import Path
    with TemporaryDirectory() as folder:
        p = example()
        svc = CreditService(Path(folder)/"credits.db")
        user = Reviewer("r1","north",True)
        cfg = {"configurable":{"thread_id":"demo-1"}}
        agent = build(svc,lambda:100,{"r1":user},crash_once=True)
        begin(agent,cfg,p)
        print("Awaiting review:",agent.get_state(cfg).next)
        try:
            decide(agent,cfg,user,p,True)
        except RuntimeError as err:
            if "simulated lost response" not in str(err):
                raise
            print(err)
        result = agent.invoke(None,cfg)
        print(result["status"], result["receipt"], "remaining cents:",svc.order(p)[1])
```

### Scoped LangChain tool execution

[tool_agent.py](agent_lab/tool_agent.py)

```python
"""Real LangChain runtime, scripted chat model, scoped read-only tool. No network."""
from langchain.agents import create_agent
from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.messages import AIMessage, ToolMessage
from langchain_core.outputs import ChatResult, ChatGeneration
from langchain_core.tools import tool
from langgraph.errors import GraphRecursionError


class FixtureModel(BaseChatModel):
    repeat: bool = False
    requested: str = "A17"

    @property
    def _llm_type(self):
        return "offline-fixture"

    def bind_tools(self, tools, **kwargs):
        return self

    def _generate(self, messages, stop=None, run_manager=None, **kwargs):
        if isinstance(messages[-1],ToolMessage) and not self.repeat:
            reply = AIMessage(content="Order status: "+messages[-1].content)
        else:
            reply = AIMessage(content="", tool_calls=[dict(name="status",
                args={"order":self.requested}, id="call-"+str(len(messages)))])
        return ChatResult(generations=[ChatGeneration(message=reply)])


def investigate(scope, requested="A17", repeat=False):
    # Supply scope from the host. Never expose a tenant selector to the model.
    records = {("north","A17"):"shipped", ("south","B9"):"pending"}
    lookups = {}
    @tool
    def status(order: str) -> str:
        """Read the status of one order in the active account."""
        if order not in lookups:
            lookups[order] = records.get((scope,order),"unavailable")
        return lookups[order]

    agent = create_agent(model=FixtureModel(repeat=repeat,requested=requested),
                         tools=[status],system_prompt="Read one order status and report it.")
    try:
        result = agent.invoke({"messages":[{"role":"user","content":"Check my order"}]},
                              config={"recursion_limit":8})
    except GraphRecursionError:
        return {"status":"limit","reads":len(lookups)}
    messages = result["messages"]
    return {"status":"finished","answer":messages[-1].content,"reads":len(lookups),
            "calls":sum(isinstance(m,ToolMessage) for m in messages)}


if __name__ == "__main__":
    for params in ({},{"requested":"B9"},{"repeat":True}):
        print(investigate("north",**params))
```

### Bounded supervisor and workers

[team.py](agent_lab/team.py)

```python
"""Offline supervisor simulation. Synthetic observations, scripted decision policies."""
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from time import monotonic


@dataclass(frozen=True)
class Job:
    role: str
    required: bool
    calls: int


def specialist(job, read, deadline, trace):
    # Each policy chooses its next permitted lookup from its observations.
    allowed = {"terms":{"policy","exception"}, "history":{"orders"}, "survey":{"feedback"}}
    key = {"terms":"policy", "history":"orders", "survey":"feedback"}[job.role]
    evidence = {}
    for _ in range(job.calls):
        if key not in allowed[job.role] or key in evidence:
            return "blocked", evidence
        remaining = deadline - monotonic()
        if remaining <= 0:
            raise TimeoutError
        trace.append((job.role,key))
        value = read(job.role,key,remaining)
        if monotonic() >= deadline:
            raise TimeoutError
        if value is None:
            return "missing", evidence
        evidence[key]=value
        if key=="policy" and value=="exception applies":
            key="exception"
        else:
            return "done", evidence
    return "limit", evidence


def supervise(read, total_calls=4, timeout=.5, parallel=2):
    if parallel < 1 or timeout <= 0 or total_calls < 0:
        raise ValueError("invalid capacity")
    jobs=[Job("terms",True,2),Job("history",True,1),Job("survey",False,1)]
    trace=[]
    deadline=monotonic()+timeout
    def bounded(job):
        try:
            end = deadline if job.required else deadline-timeout*.5
            return specialist(job,read,end,trace)
        except TimeoutError:
            return "timeout",{}
        except ConnectionError:
            return "unavailable",{}
    tasks={}
    results={}
    with ThreadPoolExecutor(max_workers=parallel) as group:
        for job in jobs:
            if job.calls <= total_calls:
                total_calls-=job.calls
                tasks[job.role]=group.submit(bounded,job)
            else:
                results[job.role]=("budget",{})
    results.update({k:v.result() for k,v in tasks.items()})
    complete=all(results[j.role][0]=="done" for j in jobs if j.required)
    return {"status":"ready" if complete else "review",
            "workers":results,"calls":len(trace),"trace":trace}


def fixture(role,key,remaining):
    return {"policy":"exception applies","exception":"retain receipt",
            "orders":"order verified","feedback":"positive"}[key]


def checks():
    result=supervise(fixture)
    assert result["status"]=="ready" and result["calls"]==4
    assert (supervise(fixture,3))["workers"]["survey"][0]=="budget"
    assert (supervise(fixture,2))["status"]=="review"
    def offline(role,key,remaining):
        if role=="history":
            raise ConnectionError
        return fixture(role,key,remaining)
    assert (supervise(offline))["status"]=="review"
    def slow(role,key,remaining):
        if role=="survey":
            if remaining < 1:
                raise TimeoutError("fixture needs one second")
        return fixture(role,key,remaining)
    result=supervise(slow,timeout=.2)
    assert result["status"]=="ready" and result["workers"]["survey"][0]=="timeout"
    print("Five supervision scenarios passed.",result)


if __name__=="__main__":
    checks()
```

## Further reading

- [A2A](https://a2a-protocol.org/latest/topics/key-concepts/)
- [MCP](https://modelcontextprotocol.io/specification/latest)
- [LangGraph interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts)
- [ReAct](https://arxiv.org/abs/2210.03629)
