import asyncio

async def bounded(values, fn, limit):
    if limit < 1:
        raise ValueError("limit")
    sem = asyncio.Semaphore(limit)
    async def one(value):
        async with sem:
            return await fn(value)
    async with asyncio.TaskGroup() as group:
        jobs = [group.create_task(one(x)) for x in values]
    return [job.result() for job in jobs]

async def square(x):
    await asyncio.sleep(0)
    return x*x

if __name__ == "__main__":
    print(asyncio.run(bounded([3, 1, 2], square, 2)))
