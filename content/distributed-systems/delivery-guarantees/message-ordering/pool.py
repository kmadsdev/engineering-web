# How often does a pool of workers let "canceled" overtake "paid"? Formula and simulation. Run: python3 pool.py
import heapq, math, random

WORK = 20                                              # ms, mean of an exponential distribution

def formula(workers, apart):
    """Behind a backlog: the other workers finish `apart` events first, then the later one wins the last race."""
    return ((workers - 1) / workers) ** apart / 2

def simulate(workers, apart, pairs, rng):
    """A log of pairs, each exactly `apart` places from its partner. Every worker is always busy."""
    free, wrong, first = [0.0] * workers, 0, {}
    for i in range(2 * (pairs // apart) * apart):
        block, place = divmod(i, 2 * apart)
        end = heapq.heappop(free) + rng.expovariate(1 / WORK)
        heapq.heappush(free, end)
        if place < apart:
            first[place] = end                         # "paid" of this order is written at `end`
        else:
            wrong += end < first[place - apart]        # "canceled" was written before it
    return wrong

if __name__ == "__main__":
    rng = random.Random(85)
    print("Backlog, the two events of an order stand side by side, 100,000 orders:")
    print("workers    wrong   simulated  formula")
    for n in (1, 2, 4, 16):
        w = simulate(n, 1, 100_000, rng)
        assert abs(w / 1e5 - formula(n, 1)) < 0.01
        print(f"{n:>7} {w:>8,} {w / 1e5:>10.1%} {formula(n, 1):>8.1%}")
    print("\nThe same, further apart in the log (simulated with 50,000 orders):")
    print("places apart  " + "".join(f"{n:>4} workers" for n in (4, 16, 64)))
    for d in (1, 3, 10, 30, 100, 300):
        cells = [simulate(n, d, 50_000, rng) / (50_000 // d * d) for n in (4, 16, 64)]
        assert all(abs(c - formula(n, d)) < 0.012 for c, n in zip(cells, (4, 16, 64)))
        print(f"{d:>12}  " + "".join(f"{c:>12.2%}" for c in cells))
    print("\nNo backlog, there's always a free worker. The second event comes later by")
    for gap in (0, 20, 100, 500):
        print(f"{gap:>5} ms: {math.exp(-gap / WORK) / 2:.2e} are overtaken")
    print("\n1 event in 1,000 is tried again after 5 s, and `paid` follows `created` after 2 s:")
    print(f"{1_000_000 / 1000:,.0f} of 1,000,000 orders a day are overtaken")
