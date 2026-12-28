import json

class PayloadError(ValueError):
    pass

def parse(raw: str) -> dict:
    try:
        obj = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise PayloadError("invalid object") from exc
    if not isinstance(obj, dict):
        raise PayloadError("expected object")
    return obj

try:
    parse("{bad}")
except PayloadError as exc:
    print(exc)
