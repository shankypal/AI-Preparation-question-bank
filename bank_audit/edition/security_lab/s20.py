import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.exceptions import InvalidTag

cipher = AESGCM(AESGCM.generate_key(bit_length=256))
nonce = os.urandom(12)
sealed = cipher.encrypt(nonce, b"demo", b"tenant-A:doc-1")
assert cipher.decrypt(nonce, sealed, b"tenant-A:doc-1") == b"demo"
try:
    cipher.decrypt(nonce, sealed, b"tenant-B:doc-1")
except InvalidTag:
    pass
else:
    raise AssertionError("wrong tenant accepted")
