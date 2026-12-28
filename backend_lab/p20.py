import asyncio

async def join(required, extra):
    async def optional():
        try:
            async with asyncio.timeout(.02):
                return await extra()
        except TimeoutError:
            return None
    async with asyncio.timeout(2):
        async with asyncio.TaskGroup() as group:
            a = group.create_task(required())
            b = group.create_task(optional())
    return a.result(), b.result()

async def lookup():
    return 42

async def slow():
    await asyncio.Event().wait()

if __name__ == "__main__":
    print(asyncio.run(join(lookup, slow)))
