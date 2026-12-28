from contextvars import ContextVar
from contextlib import contextmanager

current = ContextVar("request", default="-")

@contextmanager
def bind(value):
    token = current.set(value)
    try:
        yield
    finally:
        current.reset(token)

with bind("A"):
    try:
        with bind("B"):
            raise ValueError
    except ValueError:
        saved = current.get()
print(saved, current.get())
