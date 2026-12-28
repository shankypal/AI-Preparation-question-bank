from concurrent.futures import Future, ThreadPoolExecutor
from threading import Lock

class SingleFlight:
    def __init__(self):
        self.lock = Lock()
        self.items = {}

    def get(self, key, load):
        with self.lock:
            leader = key not in self.items
            if leader:
                self.items[key] = Future()
            job = self.items[key]
        if leader:
            try:
                job.set_result(load())
            except BaseException as exc:
                job.set_exception(exc)
                with self.lock:
                    self.items.pop(key)
                raise
        return job.result()

cache = SingleFlight()
calls = []
def load():
    calls.append(1)
    return 1

with ThreadPoolExecutor(4) as pool:
    values = list(pool.map(lambda _: cache.get("x", load), range(8)))
print(sum(values), len(calls))
