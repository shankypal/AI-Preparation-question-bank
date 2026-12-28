from math import isclose

def tpr(tp, fn):
    if any(type(x) is not int or x < 0 for x in (tp, fn)):
        raise ValueError("invalid count")
    n = tp + fn
    return (tp / n if n else None, n)

a, b = tpr(90,10), tpr(36,14)
assert isclose(a[0] - b[0], 0.18)
assert tpr(0,0) == (None,0)
