from collections import Counter
from collections.abc import Callable
from functools import wraps
from typing import ParamSpec, TypeVar

P = ParamSpec("P")
R = TypeVar("R")
attempts = Counter()

def counted(fn: Callable[P, R]) -> Callable[P, R]:
    @wraps(fn)
    def inner(*args: P.args, **kwargs: P.kwargs) -> R:
        attempts[fn.__qualname__] += 1
        return fn(*args, **kwargs)
    return inner

@counted
def twice(n: int) -> int:
    return n*2

twice(3)
print(twice(4), attempts["twice"])
