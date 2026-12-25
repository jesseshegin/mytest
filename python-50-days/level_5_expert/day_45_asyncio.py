"""
Day 45 - Asyncio
You will learn: async / await, running many waiting tasks in one thread.
"""

import asyncio
import time


async def fetch(name, delay):
    """await pauses this task and lets the others run in the meantime."""
    await asyncio.sleep(delay)           # pretend to wait for a server
    if name == "broken":
        raise ConnectionError(f"{name} failed")
    return f"{name} ({delay}s)"


async def limited_fetch(limit, name):
    async with limit:                    # only a few tasks may enter at once
        return await fetch(name, 0.1)


async def producer(queue, workers):
    for number in range(6):
        await queue.put(number)
    for _ in range(workers):
        await queue.put(None)            # tells one worker to stop


async def worker(name, queue, results):
    while (number := await queue.get()) is not None:
        await asyncio.sleep(0.05)
        results.append((name, number * number))


async def main():
    start = time.perf_counter()
    print(await asyncio.gather(fetch("a", 0.3), fetch("b", 0.2), fetch("c", 0.1)))
    print(f"Total {time.perf_counter() - start:.1f} s, not 0.6 s")

    # Collect errors rather than stopping at the first one.
    results = await asyncio.gather(fetch("ok", 0.1), fetch("broken", 0.1),
                                   return_exceptions=True)
    print(results)

    # Give up on something that takes too long.
    try:
        await asyncio.wait_for(fetch("slow", 10), timeout=0.2)
    except asyncio.TimeoutError:
        print("Too slow, gave up")

    # Be polite to servers: at most 3 requests at the same time.
    limit = asyncio.Semaphore(3)
    pages = await asyncio.gather(*(limited_fetch(limit, f"p{i}") for i in range(9)))
    print(len(pages), "pages")

    # Producer and consumers sharing a queue.
    queue, squares = asyncio.Queue(maxsize=2), []
    await asyncio.gather(producer(queue, 2), worker("w1", queue, squares),
                         worker("w2", queue, squares))
    print(sorted(square for _, square in squares))


if __name__ == "__main__":
    asyncio.run(main())

# YOUR TURN
# 1. Replace asyncio.sleep with time.sleep in fetch. What happens, and why?
# 2. Print results as they finish, using asyncio.as_completed.
# 3. Install aiohttp and download five real pages at once.
