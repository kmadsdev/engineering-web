# Overlap, outages and slowest answers of a group of copies. Run: python3 quorums.py choices|down|tail|shapes
import random, sys
from itertools import combinations, product
from math import comb, exp, log
from statistics import NormalDist

P50, P99 = 0.9, 12.0                            # one disk stores safely, in ms: half the time, 99 of 100 times
SPREAD = log(P99 / P50) / NormalDist().inv_cdf(0.99)

def fails(n, k, p):
    """Probability that fewer than k of n answer, when each one is missing with probability p."""
    return sum(comb(n, i) * p**i * (1 - p)**(n - i) for i in range(n - k + 1, n + 1))

def one_disk(n, k, slow):
    """How often ONE disk may be late, so that the wait for k of n is late with probability `slow`."""
    low, high = 0.0, 1.0
    for _ in range(80):
        middle = (low + high) / 2
        low, high = (middle, high) if fails(n, k, middle) < slow else (low, middle)
    return low

def wait(n, k, slow):
    """Milliseconds that the wait for the k-th of n disks exceeds with probability `slow`."""
    return P50 * exp(SPREAD * NormalDist().inv_cdf(1 - one_disk(n, k, slow)))

def choices():
    print(" N  W  R  W+R>N  2W>N  reads that miss   writes stop  reads stop   write p99")
    for n, w, r in [(3, 1, 1), (3, 2, 1), (3, 2, 2), (3, 3, 1), (3, 1, 3), (5, 3, 3), (5, 4, 2), (5, 2, 3), (6, 4, 3)]:
        miss = sum(min(s) >= w for s in combinations(range(n), r))
        print(f"{n:2} {w:2} {r:2}  {'yes' if w + r > n else 'no':5}  {'yes' if 2 * w > n else 'no':4} "
              f"{miss:5} of {comb(n, r):<8} {fails(n, w, .01):11.1e} {fails(n, r, .01):11.1e} {wait(n, w, .01):8.1f} ms")
        assert (miss == 0) == (w + r > n)

def down():
    print("wait for   survives   stops at 1 % each   minutes a year")
    for n in range(1, 8):
        k = n // 2 + 1
        print(f"{k} of {n}   {n - k:7}   {fails(n, k, .01):15.2e}   {fails(n, k, .01) * 525_960:13.2f}")

def tail():
    rnd = random.Random(1)
    print("sent to  wait for   p99 of the group = one disk's    p50       p99    simulated p99")
    for n, k in [(1, 1), (2, 2), (3, 3), (3, 2), (5, 3), (5, 2)]:
        runs = sorted(sorted(P50 * exp(SPREAD * rnd.gauss(0, 1)) for _ in range(n))[k - 1] for _ in range(200_000))
        p99 = runs[198_000]
        assert abs(p99 / wait(n, k, .01) - 1) < 0.04
        print(f"{n:7} {k:9}   p{100 * (1 - one_disk(n, k, .01)):<27.1f} {wait(n, k, .5):6.2f} ms {wait(n, k, .01):6.1f} ms {p99:9.1f} ms")

def shapes():
    def stop(enough, n, p=0.01):                # try all 2^n combinations of servers that are up or down
        return sum(p**(n - sum(up)) * (1 - p)**sum(up) for up in product([0, 1], repeat=n) if not enough(up))
    columns = lambda up: [up[i:i + 3] for i in (0, 3, 6)]
    cover = lambda up: all(any(c) for c in columns(up))
    full = lambda up: cover(up) and any(all(c) for c in columns(up))
    print("shape                    asked to read / write   reads stop   writes stop")
    for name, sizes, read, write, n in [
            ("votes 2+1+1, r=2, w=3", "1 / 2", lambda u: 2 * u[0] + u[1] + u[2] >= 2, lambda u: 2 * u[0] + u[1] + u[2] >= 3, 3),
            ("majority of 3", "2 / 2", lambda u: sum(u) >= 2, lambda u: sum(u) >= 2, 3),
            ("grid of 3 x 3", "3 / 5", cover, full, 9),
            ("majority of 9", "5 / 5", lambda u: sum(u) >= 5, lambda u: sum(u) >= 5, 9)]:
        print(f"{name:24} {sizes:^21} {stop(read, n):12.1e} {stop(write, n):13.1e}")

if __name__ == "__main__":
    {"choices": choices, "down": down, "tail": tail, "shapes": shapes}[sys.argv[1] if len(sys.argv) > 1 else "choices"]()
