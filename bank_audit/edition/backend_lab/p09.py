from itertools import batched
from collections.abc import Iterable, Iterator

def groups(ids: Iterable[int], size: int) -> Iterator[tuple[int, ...]]:
    if size < 1:
        raise ValueError("size")
    yield from batched(ids, size)

print(list(groups(range(5), 2)))
