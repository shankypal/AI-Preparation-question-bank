def run(decide, allowed, limit=4):
    evidence = {}
    for _ in range(limit):
        action, key = decide(dict(evidence))
        if action=="finish":
            return evidence.get(key,"review")
        if action!="lookup" or key not in allowed or key in evidence:
            return "review"
        evidence[key] = allowed[key]
    return "limit"

def policy(facts):
    return ("finish" if "A" in facts else "lookup"), "A"

assert run(lambda _:("lookup","A"),{"A":"x"})=="review"
print(run(policy,{"A":"shipped"}))
