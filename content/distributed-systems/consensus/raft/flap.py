# False elections and time without a leader, from the tail of one disk.
# Flush times are lognormal through p50 and p99. While the leader flushes, it sends no heartbeat.
# Run: python3 flap.py, or python3 flap.py curve
import sys
import numpy as np
from math import erfc, exp, log, sqrt
from statistics import NormalDist

P50, HOURS = 0.9, 8766                               # ms, hours in a year

def disk(p99):
    s = log(p99 / P50) / NormalDist().inv_cdf(0.99)
    mean = P50 * exp(s * s / 2)
    longer = np.vectorize(lambda x: erfc(log(x / P50) / s / sqrt(2)) / 2)
    return mean, 3.6e6 / mean, longer                # ms, flushes per hour, share longer than x

def false_elections(T, heartbeat, p99, n=400):
    mean, flushes, longer = disk(p99)
    q = (np.arange(n) + 0.5) / n
    first = T + T * (1 - (1 - q) ** 0.25)            # first of 4 timers drawn from T to 2T
    since = heartbeat * (np.arange(50) + 0.5) / 50   # age of the last heartbeat when the stall begins
    return flushes * longer(first[:, None] - since).mean()

def curve(p99=12, heartbeat=50):                     # for the graph: s a year without a leader
    print("timeout,false_alarms,real_crash,together")
    for T in (150, 200, 250, 300, 400, 500, 700, 1000, 1250, 1500, 2000, 3000, 4500, 6000):
        year, each = false_elections(T, heartbeat, p99) * HOURS, (1.2 * T + 2.1) / 1000
        print(f"{T},{year * each:.6g},{each:.4g},{(year + 1) * each:.6g}")

def table():
    for p99 in (12, 5):
        mean, flushes, longer = disk(p99)
        print(f"p99 {p99} ms: mean {mean:.2f} ms, {1000 / mean:.0f} flushes/s, "
              f"longer than 100 ms {longer(100):.1e}, 150 ms {longer(150):.1e}, 1 s {longer(1000):.1e}")
        for T, hb in ((150, 50), (300, 50), (500, 50), (1000, 100), (1500, 100), (3000, 100)):
            year = false_elections(T, hb, p99) * HOURS
            gone = (year + 1) * (1.2 * T + 2.1) / 1000   # plus one real crash a year
            print(f"  {T:5} to {2 * T:5} ms  {year:11.3g} false a year  {gone:8.1f} s a year without a leader")

if __name__ == "__main__":
    curve() if "curve" in sys.argv else table()
