from collections import deque

def windows(tokens, size, overlap):
    if not 0 <= overlap < size:
        raise ValueError("invalid stride")
    buf = deque()
    fresh = False
    for token in tokens:
        buf.append(token)
        fresh = True
        if len(buf) == size:
            yield tuple(buf)
            for _ in range(size-overlap):
                buf.popleft()
            fresh = False
    if fresh:
        yield tuple(buf)

assert list(windows(range(4), 4, 1)) == [(0, 1, 2, 3)]
print(list(windows(range(6), 4, 1)))
