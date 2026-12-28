def evaluate(ranked, relevant, k):
    if k <= 0:
        raise ValueError("k")
    gold = set(relevant)
    top = ranked[:k]
    hits = len(set(top) & gold)
    rr = next((1/i for i,x in enumerate(top,1) if x in gold), 0.)
    return hits/k, hits/len(gold) if gold else None, rr

print(evaluate(["x","a","a","b","y"],["a","b","c","d"],5))
