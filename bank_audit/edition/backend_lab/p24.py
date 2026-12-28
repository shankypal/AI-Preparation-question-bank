from concurrent.futures import ProcessPoolExecutor
from multiprocessing import get_context

vocab = frozenset()
def init(words):
    global vocab
    vocab = frozenset(words)

def count(row):
    return sum(x in vocab for x in row.split())

if __name__ == "__main__":
    with ProcessPoolExecutor(2, mp_context=get_context("spawn"),
                             initializer=init, initargs=(["red","blue"],)) as pool:
        print(list(pool.map(count, ["red blue", "blue lime"])))
