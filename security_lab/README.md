# Defensive Python lab

Use this for a 45-minute engineering interview. Pick a scenario, sketch the trust boundaries, implement a check, then explain how you would detect failure and recover. The five prompts in each chapter progress from fundamentals to design, incident response, a follow-up and a defensive coding exercise. The OWASP round adds ten cross-topic questions.

Give up to two points each for identifying the threatened asset, naming the enforcement boundary, testing a denial, measuring harm and explaining recovery. Award two for a concrete control with evidence, one for a plausible idea and zero for an omission. Treat an answer that gives a model final authority over sensitive actions as a critical gap.

Run the files in security_lab using Python 3.12 or later. In a virtual environment run python -m pip install -r requirements.txt, then python check.py. To try one case, run python s09.py. A silent exercise has passed its assertions. The examples use synthetic data and no external services. Only s20.py requires the cryptography package. They demonstrate individual controls with trusted inputs where stated. A passing unit test does not establish system security, fairness or legal compliance.

Tested on Python 3.14.3 with cryptography 46.0.6. The dependency range permits newer releases. Use an approved, patched release in a dedicated environment. Never run these exercises with assertions disabled.

- s01.py · Prompt injection · Enforce a narrow action contract.
- s02.py · Indirect prompt injection · Keep retrieved content from adding capabilities.
- s03.py · Jailbreak attacks · Calculate two distinct safety errors.
- s04.py · Data leakage · Project approved telemetry fields.
- s05.py · Sensitive information exposure · Create a restricted account view.
- s06.py · Training data poisoning · Flag excessive source concentration.
- s07.py · Model theft · Separate serving from export.
- s08.py · Insecure output handling · Render a model summary as HTML text.
- s09.py · Excessive agency · Reject changed or expired approvals.
- s10.py · Tool permission abuse · Intersect permission sets.
- s11.py · MCP security · Validate a reviewed tool binding.
- s12.py · Agent security · Reserve shared execution units.
- s13.py · RAG security · Gate evidence on current revision and ACL.
- s14.py · Vector database isolation · Test duplicate document IDs across tenants.
- s15.py · Authentication and authorization · Check ownership after authentication.
- s16.py · OAuth 2.0 · Check a scope after token verification.
- s17.py · RBAC and ABAC · Implement a narrow hybrid policy.
- s18.py · Tenant isolation · Partition cache entries by identity and revision.
- s19.py · PII detection and masking · Mask one narrow email pattern.
- s20.py · Encryption · Encrypt a synthetic record with authenticated context.
- s21.py · Secrets management · Build a safe error event.
- s22.py · Guardrails · Implement a fail-closed decision order.
- s23.py · Content filtering · Hold a bounded message until a decision.
- s24.py · Input and output validation · Validate a strict tool payload.
- s25.py · Model supply chain security · Check an artifact against a trusted manifest.
- s26.py · AI governance · Gate a release on scoped evidence.
- s27.py · Responsible AI · Route consequential decisions to review.
- s28.py · Bias and fairness · Compute equal opportunity metrics with denominators.
- s29.py · Explainability · Resolve citations only against authorized evidence.
- s30.py · Compliance and audit logging · Demonstrate atomic event and business writes.
