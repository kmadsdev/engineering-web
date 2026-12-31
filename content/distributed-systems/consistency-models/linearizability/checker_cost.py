# How the work of a checker grows with the number of clients that overlap. LAB-MAC: Apple M1 Max.
# k clients write k different values at the same time. When all are done, somebody reads the first
# value of all, "open". That can't be, and the checker has to try every order to be sure.
# Run: python3 checker_cost.py
import sys
from math import factorial
from pathlib import Path
from time import perf_counter
sys.path.insert(0, str(Path(__file__).parent / "build"))
from step2 import Op, check


def crowd(k, start=0):
    return [Op(f"P{i}", start + i / 100, start + 10, "write", f"v{i}") for i in range(k)]


def timed(history, **how):
    best = None
    for _ in range(3):
        t = perf_counter()
        order, _, looked = check(history, **how)
        took = perf_counter() - t
        best = took if best is None else min(best, took)
    return order, looked, best * 1000


print("clients   every order one by one           with a memory of what was seen")
print("           states          ms              states          ms")
for k in (2, 3, 4, 5, 6, 7, 8, 10, 12, 14):
    history = crowd(k) + [Op("Yann", 20, 21, "read", "open")]
    order, looked, ms = timed(history)
    assert order is None and looked == 1 + k * 2 ** (k - 1)
    plain = f"{'':>8}{'':>12}"
    tree = sum(factorial(k) // factorial(k - j) for j in range(k + 1))
    if k <= 8:
        _, all_orders, slow = timed(history, memory=False)
        assert all_orders == tree
        plain = f"{all_orders:8,}{slow:12.2f}"
    else:
        plain = f"{tree:,} (not run)".rjust(20)
    print(f"{k:5}   {plain:>24}      {looked:8,}{ms:12.2f}")

print("\nlonger histories, always 4 clients at the same time")
for rounds in (25, 50, 100, 200):
    history = []
    for r in range(rounds):
        history += crowd(4, 100 * r) + [Op("Yann", 100 * r + 20, 100 * r + 21, "read", "v0")]
    order, looked, ms = timed(history)
    print(f"{len(history):6,} operations: {looked:6,} states {ms:9.2f} ms", "" if order else "wrong")
