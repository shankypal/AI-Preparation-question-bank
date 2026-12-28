def grants(action, user, worker, task):
    return action in (user & worker & task)

assert grants("read", {"read"}, {"read","write"}, {"read"})
assert not grants("write", {"read"}, {"read","write"}, {"write"})
assert not grants("read", {"read"}, {"read"}, set())
