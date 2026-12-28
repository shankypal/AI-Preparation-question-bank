def usable(hit, current, allowed):
    doc, revision = hit
    return doc in allowed and doc in current and current[doc] == revision

versions = {"policy":3}
assert usable(("policy",3), versions, {"policy"})
assert not usable(("policy",2), versions, {"policy"})
assert not usable(("policy",3), versions, set())
