# Agent engineering lab

All examples run with synthetic data and no model keys. Tested locally on Python 3.14.3. In a fresh virtual environment install the pinned libraries, then run the scripts from this directory. Leave assertions enabled. Keep tracing disabled for this offline exercise.

```sh
python -m pip install -r requirements.txt
python workflow.py
python tool_agent.py
python team.py
python test_cases.py
```

## 1 • Prove one business effect under replay

LangGraph runs the eligibility and order checks in parallel and waits for both. A review interrupt pauses the run. The host supplies a simulated authenticated reviewer and the proposal the reviewer saw. The executor checks the reviewer again, then calls a local SQLite service. Its transaction records the operation and changes the balance together. A simulated exception after commit loses the response. Resuming the graph in this process returns the saved receipt. The initial 4,200 cents falls to 3,000 after a 1,200-cent credit. The revision changes from 1 to 2.

Change the proposal after approval or change the order revision before dispatch. Inspect how the workflow distinguishes rejection from a reconciliation request. A repeated operation key with different payload fails explicitly.

The graph uses InMemorySaver and a fresh temporary database per example. This is step recovery in a live process. It does not demonstrate recovery after a machine restart. For that, configure a durable shared checkpoint store, persist intent before dispatch, authorize thread access, add authenticated review events and retain operation receipts across the full retry horizon. A remote service must honor the operation key or expose reliable status reconciliation. After permission revocation, reconcile outstanding effects separately even if new writes are blocked. Sample identities, timestamps and tenant checks are fixtures, not an authentication service.

## 2 • Inspect a tool loop

LangChain create_agent uses a scripted BaseChatModel that emits real structured tool calls. The host supplies account scope. One request returns shipped, a different account’s order returns unavailable, and the repeating fixture reaches the graph recursion limit. The local lookup cache prevents a repeated read on the same run. The recursion bound limits graph steps, not billed requests. This tests orchestration and message flow, not a live model’s ability to choose tools.

## 3 • Supervise bounded workers

The standard-library team simulation runs three scripted specialist policies in a thread pool. A policy observation can trigger another lookup. Two workers are mandatory, one optional. Change total_calls, the exception observation and the mock service failure to compare outcomes. Five assertions cover success, optional budget exhaustion, required budget exhaustion, a required dependency failure and an optional timeout. The timeout fixture raises when its required time exceeds its allowance. Python threads cannot forcibly stop blocked remote calls. Configure real network deadlines and isolate uncooperative tools in separately managed workers.

## 4 • Test and extend

The 16 unittest cases cover scope, expiry, revoked authority, duplicate delivery, concurrent commits, malformed inputs, receipt recovery, repeated loops and more. Try adding an evaluation that records completion, policy violations, attempts and cost per success for 50 fixtures. Keep the full-service tests separate from simulated tests. The 15 framework sketches in the interview bank are independent wiring examples with placeholders. Only the accompanying LangChain and LangGraph applications and the scripted supervisor are runnable here.
