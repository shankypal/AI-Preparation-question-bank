from collections import Counter

def rag(lists, docs, budget, generate):
    scores = Counter()
    for hits in lists:
        for rank, key in enumerate(dict.fromkeys(hits),1):
            if key in docs:
                scores[key] += 1/(60+rank)
    chosen = {}
    for key in sorted(scores, key=lambda k:(-scores[k],k)):
        size = len(docs[key].split())
        if 0 < size <= budget:
            chosen[key] = docs[key]
            budget -= size
    if not chosen:
        return "insufficient"
    key, quote = generate(chosen)
    if key not in chosen or not quote.strip() or quote not in chosen[key]:
        raise ValueError("unsupported quote")
    return f"{key}: {quote}"

docs = {"A":"wrong period","B":"Returns 30 days","C":"another rule"}
print(rag([["A","B"],["C","B"]],docs,3,lambda ctx:("B","30 days")))
