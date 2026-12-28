# Audit exercises

Run inside this folder with Python 3.14 and assertions enabled. Data is synthetic. The standard library is enough for the first two files.

- `python operations.py` checks invoice span evidence, scoped read-only aggregate SQL, feature history, overlap metrics, a paired bootstrap, tool-event migration, a simulated A2A state race and normalization offsets.
- `python decisions.py` works through conditional loss, finite-horizon value, a field router, a two-by-two prompt experiment, same-width index migration, rollback, overload and a cost incident. Its outcomes are fixtures.
- `python quantitative.py` needs numpy, scikit-learn and torch. The audit ran on CPU with scikit-learn 1.9.1 and PyTorch 2.15.0. This includes a causal and padding mask perturbation test with a deliberately unmasked control. The GRPO example calculates group advantages only. It does not train a policy.
- `python slow_client.py` requires FastAPI, Starlette and HTTPX. It drives a fast sink and a deliberately stalled sink plus an in-process WebSocket client. This tests overload handling rather than real network capacity.
- The fixed evaluation suite lives in ../edition/evaluation_lab. Run python tests.py there. The supplied synthetic candidate is intentionally blocked.

No clinical, customer or production records are required. The SQL demonstration compiles only a preapproved semantic metric. Production authorization, a database role, resource bounds and independent query review remain necessary.
