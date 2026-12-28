def gate(authorized, assessment):
    if authorized is not True or assessment == "blocked":
        return "deny"
    return "allow" if assessment == "clear" else "review"

assert gate(False,"clear") == "deny"
assert gate(True,None) == "review"
assert gate(True,"clear") == "allow"
