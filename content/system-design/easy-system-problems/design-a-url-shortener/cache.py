# Which share of the clicks does a cache answer? Run: python3 cache.py
# Popularity: the link on place k gets clicks in proportion to 1 / k**s. 500 M links are clicked at all.
import math, random
from collections import OrderedDict

LINKS = 500_000_000

def groups(links, per_group=1.02):           # ranks in groups that grow by 2 %: (first rank, how many)
    a = 1
    while a <= links:
        size = min(max(1, int(a * (per_group - 1))), links - a + 1)
        yield a, size
        a += size

def table(links, s):                         # (share of one link, how many links) per group
    raw = [((a + (size - 1) / 2) ** -s, size) for a, size in groups(links)]
    total = sum(p * size for p, size in raw)
    return [(p / total, size) for p, size in raw]

def best(links, s, places):                  # the most popular links are always inside
    share = 0
    for p, size in table(links, s):
        take = min(size, places)
        share, places = share + p * take, places - take
    return share

def lru(links, s, places):                   # Che's approximation of a cache that drops the longest unused
    t = table(links, s)
    low, high = 1.0, 1e14
    for _ in range(80):                      # after how many clicks is an unused link dropped?
        life = math.sqrt(low * high)
        inside = sum(size * -math.expm1(-p * life) for p, size in t)
        low, high = (life, high) if inside < places else (low, life)
    return sum(size * p * -math.expm1(-p * life) for p, size in t)

def simulate(links, s, places, clicks=1_500_000):
    weights, total = [], 0
    for k in range(1, links + 1):
        total += k ** -s
        weights.append(total)
    cache, hits = OrderedDict(), 0
    for i, k in enumerate(random.Random(1).choices(range(links), cum_weights=weights, k=clicks)):
        if k in cache:
            cache.move_to_end(k)
            hits += i >= clicks // 2         # the first half only warms the cache up
        else:
            cache[k] = None
            if len(cache) > places:
                cache.popitem(last=False)
    return hits / (clicks - clicks // 2)

if __name__ == "__main__":
    PEAK = 34_722
    print("links in cache  memory   s=0.8 best    LRU   database/s   s=1.0 best    LRU   database/s")
    for m in (1, 5, 25, 50, 100, 250):
        c = m * 1_000_000
        a, b = lru(LINKS, 0.8, c), lru(LINKS, 1.0, c)
        print(f"{m:12} M {m * 0.3:4.1f} GB {best(LINKS, 0.8, c):12.1%} {a:6.1%} {PEAK * (1 - a):12,.0f} {best(LINKS, 1.0, c):12.1%} {b:6.1%} {PEAK * (1 - b):12,.0f}")
    print(f"most popular link, s=0.8: {table(LINKS, 0.8)[0][0] * 1e9 / 1e6:.1f} M of 1,000 M clicks a day")
    for s in (0.8, 1.0):
        print(f"links with at least one click on a day, s={s}: {sum(size * -math.expm1(-p * 1e9) for p, size in table(LINKS, s)) / 1e6:.0f} M of 500 M")
    for s in (0.8, 1.0):
        print(f"check with 100,000 links and 10,000 places, s={s}: simulated {simulate(100_000, s, 10_000):.1%}, formula {lru(100_000, s, 10_000):.1%}")
