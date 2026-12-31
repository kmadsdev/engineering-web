# The chance of an old answer, t ms after a write was confirmed. Run: python3 stale.py
import math, random
from statistics import NormalDist

def ours(trials=400_000, mean=40):
    """4 copies, one confirms, the others get the change after an exponential delay. One copy, picked at random, answers."""
    return sorted(0.0 if random.randrange(4) == 0 else random.expovariate(1 / mean) for _ in range(trials))

def mix(share, xm, alpha, lam):
    return xm * random.paretovariate(alpha) if random.random() < share else random.expovariate(lam)

def linkedin(write, R=1, trials=400_000):
    """The model of Bailis and others, 3 copies, W = 1. The delays are their fits of LinkedIn's measurements (table 3)."""
    fast = lambda: mix(.9122, .235, 10, 1.66)
    out = []
    for _ in range(trials):
        w = [write() for _ in range(3)]
        commit = min(x + fast() for x in w)                        # the first copy that has written and said so
        reads = sorted((r + fast(), r, x) for r, x in ((fast(), x) for x in w))[:R]
        out.append(max(0.0, min(x - commit - r for _, r, x in reads)))   # a read begun before this moment is old
    return sorted(out)

def smooth(tail, write, trials=60_000):
    """The same share without the luck of the rare slow writes: `tail(x)` is the exact chance that a write takes longer than x."""
    fast, waits = lambda: mix(.9122, .235, 10, 1.66), []
    for _ in range(trials):
        r = min((r + fast(), r) for r in (fast(), fast(), fast()))[1]                # the copy that answers first
        waits.append(r + min(write() + fast(), write() + fast()))                    # it's old, so another copy confirmed
    return lambda t: sum(tail(t + x) for x in waits) / trials

def when(share, p):
    lo, hi = 0.0, 1000.0
    while hi - lo > .005:
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if share(mid) > p else (lo, mid)
    return hi

def share_old(ends, t):
    return sum(e > t for e in ends) / len(ends)

def time_for(ends, sure=.999):
    return ends[int(len(ends) * sure)]

if __name__ == "__main__":
    random.seed(42)
    fast = lambda: mix(.9122, .235, 10, 1.66)
    disk = lambda: mix(.38, 1.05, 1.51, .183)
    rows = {"ours": ours(), "disk": linkedin(disk), "SSD": linkedin(fast)}
    print("   ms   formula   our store   LinkedIn disk   LinkedIn SSD")
    for t in [0, 1, 2, 5, 10, 20, 50, 100, 200, 300]:
        formula = 3 / 4 * math.exp(-t / 40)
        assert abs(formula - share_old(rows["ours"], t)) < .004
        print(f"{t:5}  {formula:8.2%}  {share_old(rows['ours'], t):9.2%}  {share_old(rows['disk'], t):13.2%}  {share_old(rows['SSD'], t):13.2%}")
    two = time_for(linkedin(disk, R=2))
    slow = smooth(lambda x: .38 * min(1, (1.05 / x) ** 1.51) + .62 * math.exp(-.183 * x), disk)
    quick = smooth(lambda x: .9122 * min(1, (.235 / x) ** 10) + .0878 * math.exp(-1.66 * x), fast)
    assert abs(slow(10) - share_old(rows["disk"], 10)) < .002 and abs(quick(1) - share_old(rows["SSD"], 1)) < .001
    print(f"99.9 % new after: formula {40 * math.log(750):.0f} ms, disk {when(slow, .001):.1f} ms, SSD {when(quick, .001):.2f} ms")
    luck = 1.645 * math.sqrt(50)                                   # of 50,000 reads 50 decide, give or take this many in 9 of 10 runs
    print(f"disk, read off from 50,000 reads: between {when(slow, (50 + luck) / 50_000):.0f} and {when(slow, (50 - luck) / 50_000):.0f} ms in 9 of 10 runs")
    late = slow(45.5) * 50_000                                     # so many are still old after 45.5 ms, and 50 may be
    print(f"disk, 45.5 ms or less: in {NormalDist(late, math.sqrt(late)).cdf(50.5):.0%} of such runs")
    print(f"disk, two copies asked (R = 2): 99.9 % new after {two:.1f} ms")
    T = 60_000
    print(f"a cart that changes once a minute, read at any moment: {3/4 * 40/T * (1 - math.exp(-T/40)):.3%} old answers")
