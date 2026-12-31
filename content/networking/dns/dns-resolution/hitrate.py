# How much a notebook saves: the formula, and a count over a simulated day. Run: python3 hitrate.py
import random

def formula(rate, ttl):
    """While one note is good, rate x ttl more guests come. One question serves 1 + rate x ttl of them."""
    return rate * ttl / (1 + rate * ttl)

def count(rate, ttl, guests=100_000, seed=1):
    dice, now, end, hits = random.Random(seed), 0.0, -1.0, 0
    for _ in range(guests):
        now += dice.expovariate(rate)            # guests come at random moments
        if now < end:
            hits += 1
        else:
            end = now + ttl
    return hits / guests

RATES = {"10 a second": 10, "one in 10 s": 0.1, "one an hour": 1 / 3600}
TTLS = [5, 60, 300, 3600, 86400]
if __name__ == "__main__":
    print("seconds       " + "".join(f"{t:>16}" for t in TTLS))
    for name, rate in RATES.items():
        cells = []
        for ttl in TTLS:
            f, c = formula(rate, ttl), count(rate, ttl)
            assert abs(f - c) < 0.01
            cells.append(f"{f:7.2%} {c:7.2%}")
        print(f"{name:14}" + "".join(f"{c:>16}" for c in cells))
    print("questions a day for the name asked once in 10 s:", [round(86400 * 0.1 * (1 - formula(0.1, t))) for t in TTLS])
