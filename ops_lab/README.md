# Offline operations lab

Run from this folder using Python 3.10 or newer. No external libraries, model credentials, accelerator or cloud account are required. All cases and prices are synthetic. The lab calculates outcomes and emits a decision. It never deploys or changes live traffic.

```sh
python test_ops.py
python release.py quality --out sample
python release.py cost
python release.py security
python release.py missing
python release.py healthy --gate
```

The optional --gate flag returns exit code 2 for STOP or HOLD. Without it the script prints the decision for inspection. The --out option writes report.json and metrics.prom inside the selected directory and replaces prior files of those names. The provided sample directory contains the quality case.

## Read the incident

Each normal arm has 900 standard and 100 regional tasks with one final record per task. All HTTP requests succeed. Blue resolves 900 tasks. Green resolves 855 standard and 60 regional tasks, totaling 915. The aggregate rate improves from 90% to 91.5%, but regional resolution drops from 90% to 60%. Regional claim support drops from 95% to 80%. At fictional rates of $2 and $8 per million input and output tokens, each task costs $0.0036. Regional cost per success rises from $0.004 to $0.006. The correct decision is STOP.

- quality — STOP for the regional regression even though the aggregate improves.
- cost — STOP when additional calls triple usage.
- security — STOP on one unauthorized effect. Investigate and reconcile independently of model quality.
- missing — HOLD when a required cohort has no candidate observations.
- healthy — ELIGIBLE_FOR_REVIEW. This is not an automatic release.

The illustrative gate requires at least 100 tasks per arm and cohort, no more than three percentage points of resolution or support loss, p95 of at most 900 ms, no more than 20% unit cost growth and zero observed unauthorized effects. These are exercise thresholds, not a statistical significance test. Production gates also require representative assignments, outcome maturity, telemetry completeness, adequate sample size and uncertainty analysis. The basic counters assume final trusted labels. A real ledger must validate uniqueness across delayed updates.

## Files and boundaries

release.py calculates nearest-rank p95, micro-averaged claim support, outcome cost, precision, recall, reciprocal rank and categorical total variation. Missing denominators stay undefined. controls.py demonstrates a local token bucket, deadline-aware retry for repeatable reads, scoped cache keys and receipt reconciliation. The in-memory examples lack distributed atomicity, persistence and production retention controls. An external service must enforce its own access rules and request deadlines.

The snapshot metrics use lab_ gauges and include an all cohort. Avoid summing all and individual cohorts together. alerts.yml is a separate production-style rule example for a continuously scraped ai_tasks_total counter with service, release and outcome labels. Increment it once per finalized task with outcome good or bad. The file does not consume the lab snapshot. Configure real scrape targets, routes, ownership and missing-series checks before use.

## Deployment rehearsal

Build locally from this folder with docker build -t ops-lab:demo . and run docker run --rm ops-lab:demo healthy --gate. For production replace the illustrative base tag with an approved digest. The Kubernetes job.yaml template uses a placeholder registry. Replace it with the tested digest. Its quality case intentionally exits 2 and fails the Job without retries. Run only in a designated test namespace after review. The example CI workflow belongs under .github/workflows with ops_lab at repository root. It asserts the failing case is detected. Replace synthetic inputs with approved real evaluation artifacts before considering a deployment gate.

The Python checks and command exit codes were executed locally. YAML files were parsed. The Docker image, hosted CI, Prometheus rules and cloud deployments were not executed. A kubectl client dry run could not discover a local Kubernetes API. Validate against your target cluster and tool versions.
