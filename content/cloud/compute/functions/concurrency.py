"""How many sandboxes a function needs, and what happens at the limit. Run: python3 concurrency.py [all]"""
import math, sys

RATE, WARM, COLD, LIMIT = 1200, 0.180, 0.360, 1000              # calls/s, s, s, sandboxes

def poisson_top(mean, share):                                   # smallest n with P(X <= n) >= share
    term = total = math.exp(-mean); n = 0
    while total < share:
        n += 1; term *= mean / n; total += term
    return n

def duration():
    print("duration  sandboxes  served/s  refused")
    for d in (0.090, 0.180, 0.430, 0.833, 1.0, 2.0):
        need, served = RATE * d, min(RATE, LIMIT / d)
        print(f"{d*1000:5.0f} ms  {need:9,.0f}  {served:8,.0f}  {1 - served/RATE:6.0%}")

def spread():
    mean = RATE * WARM
    print(f"on average {mean:.0f}, in the worst of 1,000 moments {poisson_top(mean, 0.999)}")
    print(f"all cold in the first {(COLD+WARM)*1000:.0f} ms: {RATE*(COLD+WARM):.0f} sandboxes, later {mean:.0f}")

def ramp():                                                     # 1,000 at once, then 100 more per second
    need, t = RATE * 2.0, 0
    print("second  allowed  needed  (duration 2 s, account limit raised to 5,000)")
    for t in (0, 5, 10, 14):
        print(f"{t:6}  {min(1000 + 100*t, 5000):7,}  {need:6,.0f}")

def binomial_top(n, p, share):                                  # smallest k with P(X <= k) >= share
    q = total = 0.0
    for k in range(n + 1):
        q = math.exp(math.lgamma(n+1) - math.lgamma(k+1) - math.lgamma(n-k+1) + k*math.log(p) + (n-k)*math.log(1-p))
        total += q
        if total >= share: return k
    return n

def strangers(ns=(20, 100, 500, 2000, 8000), p=0.05):           # each sandbox is busy 5 % of the time
    rows = [(n, n * p, binomial_top(n, p, 0.9999)) for n in ns]
    print("sandboxes  busy on average  room for 99.99 % of moments  factor  sold per place")
    for n, mean, top in rows:
        print(f"{n:9,}  {mean:15.0f}  {top:27}  {top/mean:6.2f}  {n/top:14.1f}")
    return rows

def recursion():                                                # each call starts two more
    alive, g = 1, 0
    while alive * 2 <= LIMIT: alive, g = alive * 2, g + 1
    hour = LIMIT * 3600 * 1.0 * 0.0000166667 + LIMIT / WARM * 3600 * 0.20 / 1e6
    print(f"generation {g}: {alive} calls, the next one passes the limit of {LIMIT:,}")
    print(f"  that's after {g*WARM:.2f} s if every sandbox is warm, after {g*(COLD+WARM):.2f} s if every one is cold")
    print(f"at the limit: {LIMIT/WARM:,.0f} calls/s, ${hour:.2f} an hour, ${hour*24:,.0f} a day")

assert round(RATE * WARM) == 216 and RATE * 2 == 2400 and round(LIMIT / RATE, 3) == 0.833
assert 1000 + 100 * 14 == RATE * 2.0 and round(RATE * (COLD + WARM)) == 648
if __name__ == "__main__":
    parts = dict(duration=duration, spread=spread, ramp=ramp, strangers=strangers, recursion=recursion)
    for name in sys.argv[1:] or parts:
        parts[name]()
