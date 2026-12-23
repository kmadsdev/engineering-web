"""One thread, 5.55 us per GET: waiting time against load, and the minute in which somebody sends KEYS *.
Run: python3 one_thread.py. A simulation with random arrivals, next to the closed form for them (M/D/1)."""
import random

S = 1e6 / 180_180                                   # us, 180,180 requests/s in the example of the Redis benchmark page
random.seed(88121)
print("load   GETs/s   mean wait us   formula   p99 us")
for load in (0.0925, 0.25, 0.5, 0.7, 0.8, 0.9, 0.95):
    n = 1_000_000 if load > 0.8 else 200_000
    wait, waits = 0.0, []
    for _ in range(n):
        waits.append(wait)
        wait = max(0.0, wait + S - random.expovariate(load / S))
    waits.sort()
    print(f"{load:5.1%} {load / S * 1e6:8,.0f} {sum(waits) / n:14.2f} {load * S / 2 / (1 - load):9.2f} {waits[int(n * 0.99)]:8.1f}")

RATE, SCAN = 100_000 / 6, 40 / 1e6 * 1000 * (40_000_000 / 6) / 1000     # GETs/s and ms: 40 ms per 1 M keys
free, t, late, seen = 0.0, 0.0, 0, {}
while t < 400:                                      # ms, KEYS arrives at 0
    start = max(t, SCAN if t < SCAN else 0, free)
    free = start + S / 1000
    if start - t > 1:
        late += 1
    seen.setdefault(int(t // 50) * 50, start - t)
    t += random.expovariate(RATE / 1000)
print(f"\nKEYS * runs for {SCAN:.0f} ms. {late:,} GETs wait longer than 1 ms, the last of them arrives {SCAN / (1 - RATE * S / 1e6):.0f} ms after it")
print("arrives ms after KEYS  " + "".join(f"{k:6}" for k in seen))
print("waits ms               " + "".join(f"{w:6.0f}" for w in seen.values()))
