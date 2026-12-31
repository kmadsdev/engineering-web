# The exact chance of a wrong yes, against the two usual formulas. Run: python3 small.py
import math


def exact(m, n, k):
    chance = [1.0] + [0.0] * m               # chance[s]: s places are set
    for _ in range(n * k):
        chance = [chance[s] * s / m + (chance[s - 1] * (m - s + 1) / m if s else 0) for s in range(m + 1)]
    return sum(c * (s / m) ** k for s, c in enumerate(chance))


print("  bits  keys  hashes     exact   (1-(1-1/m)^kn)^k   (1-e^(-kn/m))^k   exact / last")
for m, n, k in ((16, 3, 2), (64, 6, 7), (100, 10, 3), (100, 10, 7), (1000, 100, 7)):
    e = exact(m, n, k)
    a, b = (1 - (1 - 1 / m) ** (k * n)) ** k, (1 - math.exp(-k * n / m)) ** k
    assert e > a > b
    print(f"{m:6,} {n:5,} {k:7} {100 * e:8.3f} % {100 * a:16.3f} % {100 * b:15.3f} % {e / b:14.3f}")
