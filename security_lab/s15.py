def decision(principal, thread):
    if principal is None:
        return 401
    if principal != (thread["tenant"], thread["owner"]):
        return 403
    return 200

thread = {"tenant":"A","owner":"sam"}
assert decision(None, thread) == 401
assert decision(("A","lee"), thread) == 403
assert decision(("A","sam"), thread) == 200
