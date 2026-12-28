from threading import Lock
from concurrent.futures import ThreadPoolExecutor

class Budget:
    def __init__(self, units):
        self.units = units
        self.lock = Lock()

    def take(self):
        with self.lock:
            if self.units <= 0:
                return False
            self.units -= 1
            return True

budget = Budget(3)
with ThreadPoolExecutor(4) as pool:
    outcomes = list(pool.map(lambda _: budget.take(), range(10)))
assert sum(outcomes) == 3 and budget.units == 0
