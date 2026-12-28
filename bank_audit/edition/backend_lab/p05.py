from collections import OrderedDict

class LRU:
    def __init__(self, capacity: int):
        if capacity < 1:
            raise ValueError("capacity")
        self.capacity = capacity
        self.data: OrderedDict[str, int] = OrderedDict()

    def get(self, key: str) -> int:
        self.data.move_to_end(key)
        return self.data[key]

    def put(self, key: str, value: int):
        self.data[key] = value
        self.data.move_to_end(key)
        if len(self.data) > self.capacity:
            self.data.popitem(last=False)

cache = LRU(2)
cache.put("a", 1)
cache.put("b", 2)
cache.get("a")
cache.put("c", 3)
print(list(cache.data))
