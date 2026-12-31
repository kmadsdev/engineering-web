# What a waiting call keeps in memory: 2,000 of them, with and without a big text that's still needed. Run: python3 frames.py
import asyncio
import sys
import tracemalloc

COUNT = 2000


async def small(gate):
    text = "x" * 100_000
    length = len(text)
    del text                                         # let go before the wait
    await gate.wait()
    return length


async def big(gate):
    text = "x" * 100_000
    await gate.wait()
    return len(text)                                 # needed after the wait, so it has to survive


async def bare(gate):
    await gate.wait()


async def main():
    for function in bare, small, big:
        gate = asyncio.Event()
        tracemalloc.start()
        tasks = [asyncio.create_task(function(gate)) for _ in range(COUNT)]
        await asyncio.sleep(0)
        kept = tracemalloc.get_traced_memory()[0] / COUNT
        gate.set()
        await asyncio.gather(*tasks)
        tracemalloc.stop()
        print(f"{function.__name__:6} {kept / 1000:7.1f} KB for each waiting call")

print("Python", sys.version.split()[0])
asyncio.run(main())
