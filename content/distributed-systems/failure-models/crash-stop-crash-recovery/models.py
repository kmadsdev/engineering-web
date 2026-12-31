# The sums of the page: how long a vote is in danger, group sizes, and crashes with a common cause.
# Run: python3 models.py [window | groups | together]
import math, random, sys
from statistics import NormalDist

MEDIAN, P99 = 0.9, 12.0                                   # one flush in ms, lognormal between the two
SIGMA = math.log(P99 / MEDIAN) / NormalDist().inv_cdf(0.99)
RATE = 463 / 1000                                         # log entries per ms in the evening

def longer(t):
    "share of flushes that take longer than t ms"
    return 1 - NormalDist().cdf(math.log(t / MEDIAN) / SIGMA) if t > 0 else 1.0

def window():
    print("power cut after the yes   the flush is still under way")
    for t in (0.1, 0.5, 0.9, 1, 2, 3, 5, 8, 12, 20):
        print(f"{t:15} ms {longer(t):22.1%}")
    # A follower that confirms log entries before the flush: what share of the time is one of them in danger?
    # While one flush runs, new entries collect for the next. By formula: a cycle is a flush, then perhaps a rest.
    mean = MEDIAN * math.exp(SIGMA ** 2 / 2)
    n = 100_000
    rest = sum(math.exp(-RATE * MEDIAN * math.exp(SIGMA * NormalDist().inv_cdf((i + .5) / n))) for i in range(n)) / n
    formula = mean / (mean + rest / RATE)
    dice, busy, now = random.Random(7), 0.0, 0.0          # the same with dice
    for _ in range(400_000):
        flush = dice.lognormvariate(math.log(MEDIAN), SIGMA)
        busy, now = busy + flush, now + flush
        if dice.random() < math.exp(-RATE * flush):       # nobody came meanwhile
            now += dice.expovariate(RATE)
    print(f"a confirmed log entry is in danger {formula:.0%} of the time (formula), {busy / now:.0%} (simulated)")
    assert abs(longer(2) - 0.237) < 0.0005 and abs(formula - busy / now) < 0.01

def down(n, need, p=0.01):
    "share of the time in which fewer than `need` of n servers run"
    return sum(math.comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(n - need + 1, n + 1))

def groups():
    print("servers  needed  may fail  can't work   a year")
    for n in range(1, 8):
        need = n // 2 + 1
        print(f"{n:7} {need:7} {n - need:9} {down(n, need):11.5%} {down(n, need) * 525_600:10,.1f} min")
    print(f"two copies, one is enough: {down(2, 1):.3%} = {down(2, 1) * 525_600:.0f} min a year")
    assert abs(down(3, 2) - (3 * .01 ** 2 * .99 + .01 ** 3)) < 1e-12

def together():
    one = 8 / (30 * 86400)                                # down 8 s a month
    alone = 10 * one ** 3                                 # three of five, by chance
    year = 365 * 86400
    print(f"one server is down {one:.2g} of the time")
    print(f"three of five by chance: {alone:.2g} of the time = {alone * year * 1e9:.0f} ns a year")
    for share in (1e-10, 1e-6, 1e-3, 1e-2):
        both = one * share
        print(f"one crash in {1 / share:14,.0f} hits all five: {both:.2g} of the time = {both * year:.2g} s a year, "
              f"{both / alone:,.0f} times as much")

if __name__ == "__main__":
    for part in sys.argv[1:] or ["window", "groups", "together"]:
        {"window": window, "groups": groups, "together": together}[part]()
