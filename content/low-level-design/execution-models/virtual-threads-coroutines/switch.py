# How long does it take to go from one task to another? Run: python3 switch.py
import os
import shutil
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))


def child():
    import asyncio

    def counter():
        while True:
            yield
    best, best_loop = 1e9, 1e9

    def generators():
        g = counter()
        next(g)
        t0 = time.perf_counter()
        for _ in range(200000):
            next(g)
        return (time.perf_counter() - t0) / 400000 * 1e9

    async def player():
        for _ in range(100):
            await asyncio.sleep(0)

    async def both():
        t0 = time.perf_counter()
        await asyncio.gather(*[player() for _ in range(1000)])
        return (time.perf_counter() - t0) / 100000 * 1e9
    for _ in range(9):
        best = min(best, generators())
        best_loop = min(best_loop, asyncio.run(both()))
    print("Python generator|%.1f\nPython asyncio, 1,000 tasks|%.1f" % (best, best_loop))


def run(command):
    done = subprocess.run(command, capture_output=True, text=True, timeout=30)
    if done.returncode:
        sys.exit(done.stderr)
    return [line.split("|") for line in done.stdout.split("\n") if "|" in line]


if __name__ == "__main__":
    if sys.argv[1:] == ["child"]:
        child()
        sys.exit()
    import java
    classes = java.compile_("Switch")
    python = shutil.which("python3.15") or sys.executable
    with tempfile.TemporaryDirectory() as folder:
        exe = os.path.join(folder, "switch")
        cc = ["xcrun", "--sdk", "macosx", "c++"] if sys.platform == "darwin" else ["c++", "-pthread"]
        subprocess.run(cc + ["-std=c++20", "-O2", "-o", exe, os.path.join(HERE, "switch.cpp")], check=True)
        rows = run([exe]) + run([python, __file__, "child"]) + run(["node", os.path.join(HERE, "switch.js")])
        rows += run([java.find(), "-Djdk.virtualThreadScheduler.parallelism=1", "-Djdk.virtualThreadScheduler.maxPoolSize=1", "-cp", classes, "Switch"])
    print("%-34s %10s" % ("one switch, fastest round", "ns"))
    for name, ns in sorted(rows, key=lambda r: float(r[1])):
        print("%-34s %10s" % (name, format(float(ns), ",.1f") if float(ns) < 100 else format(round(float(ns)), ",")))
