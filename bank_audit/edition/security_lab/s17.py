def review(user, case):
    return bool(user.get("org") and user["org"] == case.get("org")
                and user.get("role") == "reviewer" and user.get("id")
                and user["id"] == case.get("assignee"))

u = {"org":"A", "id":"1", "role":"reviewer"}
assert review(u, {"org":"A","assignee":"1"})
assert not review(u, {"org":"B","assignee":"1"})
assert not review({}, {})
