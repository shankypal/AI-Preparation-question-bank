store = {("A","7"):"A-only", ("B","7"):"B-only"}

def read(verified_tenant, doc):
    if not verified_tenant:
        raise PermissionError("missing scope")
    return store.get((verified_tenant, doc))

assert read("A","7") == "A-only"
assert read("B","7") == "B-only"
assert read("C","7") is None
