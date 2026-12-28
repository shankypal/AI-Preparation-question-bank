from collections import Counter

def admissible(sources, cap=0.6):
    counts = Counter(sources)
    return bool(counts) and max(counts.values()) <= cap * sum(counts.values())

assert admissible(["a","b"])
assert not admissible(["a","a","b"])
assert not admissible([])
