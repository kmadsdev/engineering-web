"""How much of Mare's traffic does a cache hold? Run: python3 zipf.py  (needs numpy, a few seconds)
ideal = the cache knows which keys will be popular. che = LRU by Che's approximation. sim = a real LRU, 4 M reads."""
from collections import OrderedDict
import numpy as np

def zipf(n, s, bins=50_000):                # neighbors in rank share a bin: m keys with the same probability p
    edge = np.unique(np.geomspace(1, n + 1, bins).round().astype(np.int64))
    m = np.diff(edge)
    w = (edge[:-1] + (m - 1) / 2) ** -s
    return m, w / (m * w).sum()

def ideal(m, p, c): return np.interp(c, np.cumsum(m), np.cumsum(m * p))

def che(m, p, c):                           # find the time T after which an unread key falls out
    lo, hi = 1.0, 1e12
    for _ in range(60):
        t = (lo * hi) ** 0.5
        lo, hi = (t, hi) if (m * -np.expm1(-p * t)).sum() < c else (lo, t)
    return (m * p * -np.expm1(-p * t)).sum()

def sim(n, s, c, reads=4_000_000):
    cum = np.cumsum(np.arange(1, n + 1) ** -s)
    keys = np.searchsorted(cum, np.random.default_rng(7).random(reads) * cum[-1])
    lru, hits = OrderedDict(), 0
    for i, k in enumerate(keys.tolist()):
        if k in lru:
            lru.move_to_end(k); hits += i >= reads // 2      # the first half only warms it up
        else:
            lru[k] = 1
            if len(lru) > c: lru.popitem(last=False)
    return hits / (reads // 2)

if __name__ == "__main__":
    z = zipf(400_000, 0.8)
    print("small model, 400,000 keys, exponent 0.8, room for 1 key in 6")
    print(f"  ideal {ideal(*z, 66_667):.1%}   che {che(*z, 66_667):.1%}   sim {sim(400_000, 0.8, 66_667):.1%}")
    print("40 M fragments of 3 KB, 100,000 reads/s\nexponent    GB   ideal     LRU   misses/s with LRU")
    for s, sizes in ((0.8, (10, 20, 40, 64, 78, 100)), (0.6, (20,)), (1.0, (20,))):
        z = zipf(40_000_000, s)
        for gb in sizes:
            c = gb * 1e9 / 3000; h = che(*z, c)
            print(f"{s:8} {gb:5} {ideal(*z, c):7.1%} {h:7.1%} {100_000 * (1 - h):10,.0f}")
