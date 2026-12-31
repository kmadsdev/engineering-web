# How often a window is hit: rate x rate x window. Run: python3 often.py
import random

YEAR = 365.25 * 86400
def in_words(s):
    for size, name in ((YEAR, "years"), (3600, "hours"), (1, "s")):
        if s >= size: return f"{s / size:,.0f} {name}"

if __name__ == "__main__":
    print("rate per object     window   rate x window   objects     one overlap in")
    for label, rate in (("2 a day", 2 / 86400), ("1,000 a second", 1000)):
        objects = 6_000_000 if rate < 1 else 1
        for window, name in ((50e-9, "50 ns"), (5e-3, "5 ms")):
            every = in_words(1 / (rate * rate * window * objects)) if rate * window < 0.1 else "practically always"
            print(f"{label:16}{name:>10}{rate * window:16.1e}{objects:10,}{every:>19}")
    random.seed(7)                                       # the formula against random arrivals
    for rate, window, name, n in ((1000, 50e-9, "50 ns", 20_000_000), (1, 5e-3, "5 ms", 1_000_000)):
        hits = sum(random.expovariate(rate) < window for _ in range(n))
        print(f"simulated: {n:,} arrivals at {rate:,} a second, {hits} of them within {name} of the one before. Formula: {n * rate * window:.0f}")
    pairs = 1 - (1 - 0.005 / 1) ** 2                     # two requests at any moment of the same second
    print(f"a pair within the same second, window 5 ms: {100 * pairs:.1f} %")
