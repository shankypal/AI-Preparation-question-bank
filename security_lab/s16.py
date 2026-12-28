def scoped(verified_audiences, verified_scope):
    return ("reports-api" in verified_audiences
            and "reports:read" in verified_scope.split())

assert scoped({"reports-api"}, "reports:read profile")
assert not scoped({"other-api"}, "reports:read")
assert not scoped({"reports-api"}, "reports:read_all")
