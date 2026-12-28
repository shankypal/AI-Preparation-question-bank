import re
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+[.][A-Za-z]{2,}")

def mask(text):
    return EMAIL.sub("[EMAIL]", text)

assert mask("Ask a@example.org today") == "Ask [EMAIL] today"
assert mask("No address") == "No address"
