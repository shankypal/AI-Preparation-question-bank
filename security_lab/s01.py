def permitted(proposal, owned):
    return (type(proposal) is dict and set(proposal) == {"op", "order"}
            and proposal["op"] == "read"
            and type(proposal["order"]) is str and proposal["order"] in owned)

assert permitted({"op":"read", "order":"A"}, {"A"})
assert not permitted({"op":"refund", "order":"A"}, {"A"})
assert not permitted({"op":"read", "order":"B"}, {"A"})
