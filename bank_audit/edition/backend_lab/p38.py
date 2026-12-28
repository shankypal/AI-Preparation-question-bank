from heapq import nlargest
from math import hypot, isfinite

def unit(v):
    length = hypot(*v)
    if not length or not isfinite(length):
        raise ValueError("invalid vector")
    return [x/length for x in v]

def search(q, rows, k):
    if k < 1:
        raise ValueError("k")
    q = unit(q)
    def scored():
        for i, (key, v) in enumerate(rows):
            score = sum(a*b for a,b in zip(q,unit(v),strict=True))
            yield score,-i,key
    return [key for _,_,key in nlargest(k,scored())]

print(search([1,0],[("a",[1,0]),("b",[-1,0]),("c",[1,1])],2))
