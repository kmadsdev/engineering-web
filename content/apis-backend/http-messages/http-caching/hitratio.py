"""How many answers come from a copy? Requests arrive at random, the first one after the end of a copy pays. Run: python3 hitratio.py"""
import random
EDGES, LIVES = 40, (1, 10, 60, 600, 3600, 86400)
PRODUCTS = {"teapot, 1,000 a second": 1000.0, "a mug, 1 a second": 1.0, "an old vase, 1 an hour": 1 / 3600}

def ratio(rate, life):                      # per round: one miss, then rate x life hits on average
    return rate * life / (1 + rate * life)

def cell(rate, life):
    share = "%.2f" % (100 * ratio(rate, life))
    return "%9s" % (">99.99" if share == "100.00" else share)

def simulated(rate, life, n=40_000):
    rnd, t, end, hits = random.Random(3), 0.0, 0.0, 0
    for _ in range(n):
        t += rnd.expovariate(rate)
        if t < end: hits += 1
        else: end = t + life
    return hits / n

if __name__ == "__main__":
    assert round(ratio(25, 60), 5) == 0.99933   # by hand: 25 x 60 = 1,500 hits for each miss, 1,500 / 1,501
    print("share of answers from the copy, %, at one of 40 edges")
    print("%-26s" % "lifetime" + "".join("%9s" % n for n in ("1 s", "10 s", "1 min", "10 min", "1 h", "1 day")))
    for name, rate in PRODUCTS.items():
        print("%-26s" % name + "".join(cell(rate / EDGES, life) for life in LIVES))
        for life in LIVES:
            assert abs(ratio(rate / EDGES, life) - simulated(rate / EDGES, life)) < 0.01
    print("%-26s" % "old vase, one shared copy" + "".join(cell(1 / 3600, life) for life in LIVES))
    print("\nhit ratio   10,000 requests a second: this many reach the shop")
    for h in (0, 90, 95, 99, 99.9):
        print("%6.1f %%  %8s" % (h, format(round(10000 * (100 - h) / 100), ",")))
