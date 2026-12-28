RIGHTS = {"production_worker":{"load"}, "release_manager":{"promote"}}

def allowed(role, action):
    return action in RIGHTS.get(role, set())

assert allowed("production_worker","load")
assert not allowed("production_worker","export")
assert not allowed("staging_worker","load")
