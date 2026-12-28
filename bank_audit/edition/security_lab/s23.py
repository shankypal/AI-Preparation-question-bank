def release(parts, limit=100):
    saved = []
    size = 0
    for part in parts:
        size += len(part)
        if size > limit:
            return None
        saved.append(part)
    text = "".join(saved)
    return None if "[HOLD]" in text else text

assert release(["[HO","LD]"]) is None
assert release(["hello"]) == "hello"
assert release(["123"], 2) is None
