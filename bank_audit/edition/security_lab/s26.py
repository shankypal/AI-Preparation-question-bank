def ready(release, evidence):
    required = {"risk_review","evaluation","approval","rollback"}
    return bool(release and evidence.get("owner")
                and all(evidence.get(item) == release for item in required))

e = dict.fromkeys(["risk_review","evaluation","approval","rollback"], "v2")
e["owner"] = "service-owner"
assert ready("v2", e)
assert not ready("v3", e)
