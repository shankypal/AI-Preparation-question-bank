def records(fetch):
    cursor = None
    seen = set()
    while True:
        if cursor in seen:
            raise RuntimeError("cursor cycle")
        seen.add(cursor)
        rows, cursor = fetch(cursor)
        yield from rows
        if cursor is None:
            return

pages = {None: ([1], "a"), "a": ([], "b"), "b": ([2, 3], None)}
print(list(records(pages.__getitem__)))
