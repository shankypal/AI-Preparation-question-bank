from typing import Protocol

class Reader(Protocol):
    def read(self, key: str) -> str | None: ...

class Store:
    def __init__(self, data: dict[str,str]):
        self.data = data

    def read(self, key: str) -> str | None:
        return self.data.get(key)

def resolve(reader: Reader, key: str) -> str:
    value = reader.read(key)
    return "missing" if value is None else value

db = Store({"a":"ok"})
print(resolve(db,"a"), resolve(db,"b"))
