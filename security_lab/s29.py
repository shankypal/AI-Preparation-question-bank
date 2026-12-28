def resolve(ids, allowed_evidence):
    if not ids or any(i not in allowed_evidence for i in ids):
        return None
    return [allowed_evidence[i] for i in ids]

evidence = {"v2:p4":"Returns within 30 days."}
assert resolve(["v2:p4"], evidence) == ["Returns within 30 days."]
assert resolve(["v1:p4"], evidence) is None
assert resolve([], evidence) is None
