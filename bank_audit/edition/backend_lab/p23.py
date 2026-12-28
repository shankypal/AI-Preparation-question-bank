from concurrent.futures import ProcessPoolExecutor
from multiprocessing import get_context

def partial(bounds):
    return sum(i*i for i in range(*bounds))

if __name__ == "__main__":
    with ProcessPoolExecutor(2, mp_context=get_context("spawn")) as pool:
        print(sum(pool.map(partial, [(0,5),(5,10)])))
