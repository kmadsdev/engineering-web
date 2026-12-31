# What an await costs when there's nothing to wait for: the smallest of many short rounds. Run: python3 cost.py
import asyncio
import selectors
import shutil
import subprocess
import sys
from time import perf_counter_ns

N, ROUNDS = 5000, 40


def plain(x):
    return x + 1


async def easy(x):
    return x + 1


async def call():
    s = 0
    for _ in range(N):
        s = plain(s)
    return s


async def coroutine():
    s = 0
    for _ in range(N):
        s = await easy(s)
    return s


async def future():
    done = asyncio.get_running_loop().create_future()
    done.set_result(1)
    s = 0
    for _ in range(N):
        s += await done
    return s


async def turn():
    s = 0
    for _ in range(N):
        await asyncio.sleep(0)
        s += 1
    return s


async def ask():                                     # what the loop does once in each turn
    news = selectors.DefaultSelector()
    s = 0
    for _ in range(N):
        news.select(0)
        s += 1
    news.close()
    return s


async def task():
    s = 0
    for _ in range(N):
        s = await asyncio.create_task(easy(s))
    return s


async def crowd():
    return sum(await asyncio.gather(*(easy(0) for _ in range(N))))


async def main():
    rows = {"a call": call, "await a coroutine that needn't wait": coroutine, "await a future that's done": future,
            "await sleep(0), one turn of the loop": turn,
            "asking the system for news, alone": ask, "await create_task(...)": task,
            "gather of 5,000 tasks, each": crowd}
    best = {}
    for _ in range(ROUNDS):
        for name, run in rows.items():
            start = perf_counter_ns()
            assert await run() == N
            best[name] = min(best.get(name, 1e9), (perf_counter_ns() - start) / N)
    return [(f"Python {sys.version_info[0]}.{sys.version_info[1]}", name, ns) for name, ns in best.items()]

if __name__ == "__main__":
    lines = asyncio.run(main())
    node = shutil.which("node")
    if node:
        out = subprocess.run([node, "cost.js"], capture_output=True, text=True, timeout=30, check=True).stdout
        lines += [(who, name, float(ns)) for who, name, ns in (line.split("|") for line in out.splitlines())]
    for who, name, ns in lines:
        print(f"{who:12} {name:38} {ns:7.1f} ns")
