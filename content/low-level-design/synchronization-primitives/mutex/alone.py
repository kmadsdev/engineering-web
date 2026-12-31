"""Starts alone.c (with locks.h and build/porter.h), then times a lock in Python. Run: python3 alone.py"""
import pathlib, sys, threading, time
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / "build"))
from run import run

def bare(n):
    x = 0
    for _ in range(n): x += 1
def locked(n, lock=threading.Lock()):
    x = 0
    for _ in range(n):
        with lock: x += 1
def fastest(f, n=5000):
    best = 9e9
    for _ in range(200):
        start = time.perf_counter_ns(); f(n); best = min(best, time.perf_counter_ns() - start)
    return best / n

if run(pathlib.Path(__file__).with_name("alone.c")): sys.exit("alone.c failed")
print(f"Python {sys.version.split()[0]}: x += 1 takes {fastest(bare):.0f} ns, and {fastest(locked):.0f} ns inside `with lock:`")
