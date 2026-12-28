def valid(data):
    return (type(data) is dict and set(data) == {"units"}
            and type(data["units"]) is int and 1 <= data["units"] <= 10)

assert valid({"units":2})
assert not valid({"units":True})
assert not valid({"units":11})
assert not valid({"units":2,"owner":"other"})
