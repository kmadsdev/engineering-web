# 400,000 rows that come at random, 5,000 a second on average, for one writer: 1 ms per flush + 20 us per row. Run: python3 load.py   or   load.py 1.6 (ms per flush, with the way)
import random, sys
F, V, RATE, ROWS = float((sys.argv + ["1"])[1]) / 1000, 0.00002, 5000, 400_000
random.seed(7); t, came = 0.0, []
for _ in range(ROWS): t += random.expovariate(RATE); came.append(t)

def simulate(size, limit):
    i, free, waits, busy, flushes = 0, 0.0, [], 0.0, 0
    while i < ROWS:
        full = came[i + size - 1] if i + size <= ROWS else float("inf")
        start = max(free, min(full, came[i] + limit, came[-1] + limit))
        n = 0
        while i + n < ROWS and n < size and came[i + n] <= start: n += 1
        free = start + F + n * V
        waits += [free - c for c in came[i:i + n]]; busy += F + n * V; flushes += 1; i += n
    waits.sort()
    return [1000 * waits[int(q * len(waits))] for q in (0.5, 0.99)] + [100 * busy / came[-1], ROWS / flushes]

if __name__ == "__main__":
    print("rule                        median ms    p99 ms    busy   rows per flush")
    for name, size, limit in [(f"wait for {n}", n, float("inf")) for n in (6, 7, 8, 12, 16, 25, 50, 100, 250, 1000)] + \
                             [("take what's there", 1000, 0), ("1,000 rows or 2 ms", 1000, .002), ("1,000 rows or 5 ms", 1000, .005)]:
        median, p99, busy, rows = simulate(size, limit)
        print(f"{name:24} {median:12.1f} {p99:9.1f} {busy:6.0f} % {rows:12.1f}")
        if name == "wait for 1000": assert abs(median / (1000 * (499.5 / RATE + F + size * V)) - 1) < 0.02     # by hand: half the fill time + the flush
