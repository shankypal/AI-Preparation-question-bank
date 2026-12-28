from concurrent.futures import ThreadPoolExecutor

def read(key: str) -> int:
    return {"a":1, "b":2, "c":3}[key]

with ThreadPoolExecutor(max_workers=2) as pool:
    print(list(pool.map(read, ["c","a","b"], buffersize=4)))
