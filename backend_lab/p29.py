from bisect import bisect_right

def page(ids, after, limit):
    if not 1 <= limit <= 100:
        raise ValueError("limit")
    start = 0 if after is None else bisect_right(ids, after)
    rows = ids[start:start+limit+1]
    cursor = rows[limit-1] if len(rows)>limit else None
    return rows[:limit], cursor

print(page([1,4,7,9], 1, 2))
