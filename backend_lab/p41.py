def answer(question, allowed):
    wanted = set(question.casefold().split())
    score, best = 0, "insufficient"
    for key, text in allowed:
        common = len(wanted & set(text.casefold().split()))
        if common > score and common*2 >= len(wanted):
            best = f"{key}: {text}"
            score = common
    return best

docs = [("P1","Return window 30 days."),("P2","Shipping takes time.")]
assert answer("warranty",docs)=="insufficient"
print(answer("return window",docs))
