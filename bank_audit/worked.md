# Five focused interview cases

These are worked extensions to the numbered rounds. The fixtures are small enough to check by hand.

## 1.1.2 · Would you pay $2 to review a transaction?

**Interviewer** — A calibrated model predicts a 3% chance of a $100 loss. Review prevents the entire loss. Show your calculation and explain when the decision reverses.

**Spoken answer** — I get an expected loss of $3, so spending $2 saves $1 on average. The decision threshold is 2%. Loss variance is 100² × 0.03 × 0.97 = 291 dollars squared. That spread is a property of individual losses. It does not tell me how certain the probability estimate is. I would check calibration on future transactions and estimate uncertainty by customer.

**Follow-up** — Review prevents only half the loss. Now it saves $1.50 before its $2 cost, so I would skip it under these assumptions. If capacity is limited, rank by expected net benefit and monitor outcomes for bypassed cases.

**Evidence** — In [quantitative.py](lab/quantitative.py), logistic regression wins average precision 0.701 to 0.646. The alternative wins the fixture's held-out cost 550 to 616 after threshold selection on validation data. Inspect each cohort before choosing. [Average precision definition](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.average_precision_score.html)

## 1.4.1 · Can a greedy decision be wrong even with perfect immediate rewards?

**Interviewer** — Waiting costs nothing now. Review costs $2 now and removes next period's expected $3 loss. Discount the next period by 0.9.

**Spoken answer** — My state records whether risk remains open and how much time is left. Review transitions to cleared. Waiting leaves the risk open. The greedy rule waits because zero beats minus two. Using immediate reward plus discounted expected next value, waiting scores −2.70 and review scores −2. I review. If the discount falls below two thirds, waiting wins this particular two-period calculation.

**Follow-up** — Historical agents always reviewed high-risk items. Can offline logs establish the value of waiting on those items? No. There are no outcomes for that action at those states. Importance weighting cannot recover absent support. Restrict the comparison to supported decisions, report the excluded fraction and seek separately approved evidence for any expansion. [Decision fixture](lab/decisions.py)

## 3.1.1 · Why did a correct phrase highlight the wrong span?

**Interviewer** — The source contains Cafe followed by a combining acute accent, a space and X. The model sees NFC text. Return the position of X and build a lexical baseline.

**Spoken answer** — In zero-based Unicode code points X moves from 6 to 5 after composition. I store a mapping from normalized spans back to original ranges, retain the original text and label offsets with their unit. I test composed and decomposed strings plus emoji and non-Latin scripts. For a lexical baseline I fit IDF on training documents only. With two documents, a term in one has smoothed IDF 1 + ln(3/2), about 1.405. A term in both gets 1. I multiply by term frequency, normalize the vectors and rank by cosine.

**Follow-up** — For two documents “red apple” and “green apple”, a query “red” scores about 0.815 against the first document and zero against the second with raw counts. A query containing only unseen words gives a zero vector. Route it to a fallback or abstain. Compare character n-grams and embeddings on the same queries. [Offset fixture](lab/operations.py)

## 16.5.3 · Can you handle a provider outage and a tenfold spike?

**Interviewer** — Demand jumps from 20 to 200 requests per second. The approved secondary can serve 60 per second. You can queue 60 requests. What do clients see?

```text
Signed route snapshot → gateway → tenant quota → admission decision
                                                  ├─ critical reads → approved secondary
                                                  ├─ deferrable jobs → bounded queue → worker
                                                  └─ excess → controlled refusal and retry guidance
```

**Spoken answer** — Assuming the queue starts empty, the first second serves 60, defers 60 and refuses 80. Each additional saturated second refuses 140 if the buffer stays full. When arrivals fall to 20, spare capacity is 40 per second, so draining 60 takes 1.5 seconds in a fluid model. I would reserve service for critical work and enforce deadlines so old jobs cannot starve.

**Follow-up** — With unbounded buffering, five minutes adds 42,000 jobs and clearing them at 40 per second takes 17.5 minutes. I would reject that plan for an interactive deadline. Disable automatic retries of ambiguous writes, use a durable operation key and reconcile before replay. Reopen the primary gradually after successful probes, stable error rates and acceptable queue age. [Overload fixture](lab/decisions-run.txt)

## 17.4.1 · How can correct SQL syntax inflate revenue?

**Interviewer** — Two $7 orders have three qualifying detail rows between them. The assistant returns $21. Fix it without letting the model issue unrestricted SQL.

**Spoken answer** — I first check the grain of each input. One order has two matching lines, so summing after the join counts that order twice. I compile an approved metric and date range to a fixed query with a tenant filter from the authenticated session. An EXISTS predicate checks for qualifying lines while preserving one row per order. I expect $14. SUM of DISTINCT amounts would lose a legitimate order and give $7.

**Follow-up** — Reject unknown metrics before execution. Test missing and repeated lines, identical order IDs across tenants and an empty period. Compare cents with a separate ledger total. Limit the read-only role, execution time and output size, including for aggregate requests. Return the metric definition and as-of time so a user can reproduce the number. [Runnable SQLite example](lab/operations.py)
