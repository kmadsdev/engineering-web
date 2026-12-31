# What one change costs: the whole list copied, only the way copied, and written in place. Run: python3 bench.py
import os, random, sys
from dataclasses import make_dataclass, replace
from time import perf_counter_ns as now
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step1 import Price
from step3 import SharedList

def whole(plain, ink, shared, places):          # a new version that nobody can write to
    for i in places:
        new = list(ink); new[i] = 1799; new = tuple(new)
def soft(plain, ink, shared, places):           # the copy stays an ordinary list
    for i in places:
        new = plain.copy(); new[i] = 1799
def path(plain, ink, shared, places):
    for i in places:
        new = shared.replaced(i, 1799)
def bare(plain, ink, shared, places):           # the same nodes, without checking and wrapping them
    root, level = shared.root, shared.depth - 1
    for i in places:
        new = shared._copy(root, level, i, 1799)
def in_place(plain, ink, shared, places):
    for i in places:
        plain[i] = 1799
def read_plain(plain, ink, shared, places):
    for i in places:
        value = plain[i]
def read_shared(plain, ink, shared, places):
    for i in places:
        value = shared[i]
def few_fields(price, places):
    for i in places:
        new = replace(price, cents=i)

WAYS, SIZES = [whole, soft, path, bare, in_place, read_plain, read_shared], [100, 1_000, 10_000, 100_000, 1_000_000]

if __name__ == "__main__":
    dice, best = random.Random(5), {}
    Wide = make_dataclass("Wide", ["cents"] + [f"f{k}" for k in range(39)], frozen=True)
    prices = {3: Price(1999, "EUR", "regular"), 40: Wide(*range(40))}
    data = {n: (list(range(1999, 1999 + n)), tuple(range(1999, 1999 + n)), SharedList.of(range(1999, 1999 + n))) for n in SIZES}
    def clock(key, work, *args):
        start = now(); work(*args)
        best[key] = min(best.get(key, 1e18), (now() - start) / len(args[-1]))
    for turn in range(40):
        for n in SIZES:
            for way in WAYS:
                times = max(1, min(1_000, 200_000 // n)) if way in (whole, soft) else 1_000
                clock((way, n), way, *data[n], [dice.randrange(n) for _ in range(times)])
        for fields, price in prices.items():
            clock(fields, few_fields, price, range(1_000))
    print("ns for one step        " + "".join(f"{n:>13,}" for n in SIZES))
    names = ["whole copy, in ink", "whole copy, a list", "copy only the way", "  its nodes alone", "write in place", "read, plain list", "read, shared list"]
    for name, way in zip(names, WAYS):
        print(f"{name:23}" + "".join(f"{best[way, n]:13,.0f}" for n in SIZES))
    n = SIZES[-1]
    print(f"whole copy / way copied at 1,000: {best[whole, 1000] / best[path, 1000]:.1f}, at 1,000,000: {best[whole, n] / best[path, n]:,.0f}")
    print(f"100 changes a second in a million items keep one core busy: {best[whole, n] / 1e5:.0f} % or {best[path, n] / 1e5:.2f} %")
    print(f"replace() with 3 fields: {best[3]:,.0f} ns, with 40 fields: {best[40]:,.0f} ns")
