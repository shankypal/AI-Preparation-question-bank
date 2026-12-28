from functools import wraps

def retry(attempts, sleep):
    if attempts < 1:
        raise ValueError("attempts")
    def decorate(fn):
        @wraps(fn)
        def call(*args, **kwargs):
            for i in range(attempts):
                try:
                    return fn(*args, **kwargs)
                except TimeoutError:
                    if i+1 == attempts:
                        raise
                    sleep(2**i)
        return call
    return decorate

delays = []
answers = iter([None, None, "ok"])

@retry(3, delays.append)
def read():
    value = next(answers)
    if value is None:
        raise TimeoutError
    return value

print(read(), delays)
