from hashlib import sha256

def accepted(content, trusted_digest):
    return sha256(content).hexdigest() == trusted_digest

approved = sha256(b"fixture-v1").hexdigest()
assert accepted(b"fixture-v1", approved)
assert not accepted(b"fixture-v2", approved)
