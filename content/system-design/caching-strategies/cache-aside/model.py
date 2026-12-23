"""Maré's cache in numbers: load by hit ratio, hits by expiry, races, and an emptied cache. Run: python3 model.py
A model of the reference shop, not a measurement. Popularity follows Zipf with exponent 0.8 (set)."""
import math
READS, LIMIT, KEYS, CPU, S = 100_000, 12_000, 40_000_000, 0.002, 0.8

def misses(hit): return READS * (1 - hit)
def hits_by_expiry(rate, seconds): return rate * seconds / (1 + rate * seconds)   # one key
def stale(rate, window): return 1 - math.exp(-rate * window)                     # a reader is on the way in the window (seconds)

def popularity(bins=3000):
    """Neighbors in rank share a bin: (number of keys, reads/s of one key)."""
    edges = sorted({round(KEYS ** (i / bins)) for i in range(bins + 1)} | {KEYS + 1})
    raw = [(b - a, ((a + b - 1) / 2) ** -S) for a, b in zip(edges, edges[1:])]
    total = sum(n * w for n, w in raw)
    return [(n, READS * w / total) for n, w in raw]

def warm_up(empty, minutes, limit=LIMIT):
    """The share `empty` of all keys is lost. At most `limit` loads/s reach the database, the rest is refused.
    No copy expires, nobody loads a key twice. Returns [(minute, hit ratio, share of readers refused, keys back)]."""
    keys, normal = popularity(), 1000 * (1 - empty)         # the full part keeps its usual misses
    cold, rows, dt = [1.0] * len(keys), [], 1.0
    for second in range(int(minutes * 60) + 1):
        miss = empty * sum(n * r * c for (n, r), c in zip(keys, cold)) + normal
        served = min(1, limit / miss)
        rows.append((second / 60, 1 - miss / READS, miss * (1 - served) / READS,
                     empty * sum(n * (1 - c) for (n, r), c in zip(keys, cold))))
        cold = [c * math.exp(-r * served * dt) for (n, r), c in zip(keys, cold)]
    return rows

if __name__ == "__main__":
    print("hits     misses/s  busy cores  of 24")
    for hit in (0.99, 0.98, 0.95, 0.88, 0.825, 0):
        print(f"{100 * hit:4.1f} %  {misses(hit):8,.0f}  {misses(hit) * CPU:10.0f}  {misses(hit) * CPU / 24:5.0%}")
    print("\nexpiry   average key (0.0025/s)  popular key (10/s)")
    for name, t in (("10 s", 10), ("60 s", 60), ("1 h", 3600), ("24 h", 86400)):
        print(f"{name:6}  {hits_by_expiry(0.0025, t):18.1%}  {hits_by_expiry(10, t):18.2%}")
    keys = popularity()
    top, reads, hottest = 0, 0, keys[0][1]
    for n, r in keys:
        if top < 1000: top, reads = top + n, reads + n * r
    print(f"\nhottest fragment {hottest:.0f} reads/s, rank 1,000 {hottest * 1000 ** -S:.1f}, mean of the first 1,000 {reads / top:.1f}")
    expiry = sum(n * r / (1 + r * 86400) for n, r in keys)
    print(f"misses/s from an expiry of 24 h {expiry:.0f}, with popular prices and deletes {expiry + 17 + 2.3:.0f}")
    print("\nstale stores             misses/s  window ms   per change  changes/day  per day")
    for name, rate, ms, changes in (("average key", 0.000025, 1, 200_000), ("popular, expired", 1 / 60, 1, 2000), ("popular, second change", 10, 1, 2000),
                                    ("popular, early delete", 10, 5, 2000), ("hottest, second change", hottest, 1, 0),
                                    ("average, replica", 0.0025, 18.5, 200_000), ("popular, replica", 10, 18.5, 2000), ("hottest, replica", hottest, 18.5, 0)):
        p = stale(rate, ms / 1000)
        print(f"{name:23}  {rate:8.6g}  {ms:9}  {p:11.7%}  {changes or '-':>11}  {f'{p * changes:.3f}' if changes else '-':>7}")
    for title, empty in (("whole cache empty", 1), ("1 of 6 primaries empty", 1 / 6)):
        rows = warm_up(empty, 60)
        print(f"\n{title}\nminute  hits     refused")
        for m in (0, 1, 2, 5, 10, 20, 30, 60):
            _, hit, refused, _ = rows[m * 60]
            print(f"{m:6}  {abs(hit):6.1%}  {refused:7.1%}")
        done = next(i for i, row in enumerate(rows) if row[2] == 0)
        print(f"nobody refused after {done} s = {done / 60:.1f} min, hits {rows[done][1]:.1%}, {rows[done][3] / 1e6:.1f} M fragments back")
        if empty == 1:                                          # the sums by hand on the page
            assert abs(done * LIMIT - rows[done][3]) < 0.01 * rows[done][3] and round(rows[done][1], 2) == 0.88
    assert round(0.99 ** 40, 2) == 0.67 and round(0.99 ** 521, 3) == 0.005 and round(600 / 601, 4) == 0.9983
