from collections import deque

def recent(turns, k):
    if k < 1:
        raise ValueError("capacity")
    return list(deque(turns,maxlen=k))

print(recent(["first","second","third","fourth"],2))
