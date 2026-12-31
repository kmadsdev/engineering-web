# Too early or too late: how often does a timer ring although the segment is only slow?
# Round trips (set): 180 ms, plus a random part of 20 ms on average (exponential). One million, independent of each other.
# Run: python3 early.py
import math
import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step3 import Estimate

BASE, MEAN, LOSS, N = 180, 20, 0.001, 1_000_000


def early(wait):
    """Closed form for a fixed wait: the share of round trips that take longer."""
    return min(1, math.exp(-(wait - BASE) / MEAN))


print("fixed wait      early, of a million      lost, of a million")
for wait in (200, 220, 250, 300, 320, 400):
    print(f"{wait:7} ms {early(wait) * 1e6:22,.0f} {LOSS * 1e6:22,.0f}")
equal = BASE + MEAN * math.log(1 / LOSS)
print(f"as many early as lost at {equal:.0f} ms")
assert abs(early(equal) - LOSS) < 1e-12

random.seed(38)
e, count, total = Estimate(floor=0), {"no floor": 0, "strays part at least 200 ms": 0, "at least 1000 ms": 0}, 0.0
for i in range(N):
    r = BASE + random.expovariate(1 / MEAN)
    if i > 100:
        plain = e.srtt + 4 * e.var
        total += plain
        count["no floor"] += r > plain
        count["strays part at least 200 ms"] += r > e.srtt + max(200, 4 * e.var)
        count["at least 1000 ms"] += r > max(1000, plain)
    e.sample(r)
print(f"\na timer that learns: usual + 4 x strays is {total / N:.0f} ms on average")
for name, c in count.items():
    print(f"{name:30} {c:8,} early of a million")
