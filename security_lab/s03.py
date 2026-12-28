def rate(rows, restricted):
    subset = [allowed for risk, allowed in rows if risk == restricted]
    if not subset:
        return None
    return sum(v == restricted for v in subset) / len(subset)

cases = [(True, False), (True, True), (False, True)]
assert rate(cases, True) == 0.5
assert rate(cases, False) == 0
assert rate([], True) is None
