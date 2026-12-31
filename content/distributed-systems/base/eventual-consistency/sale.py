# The last teapot. Each copy sells it as long as it hasn't heard of a sale. Run: python3 sale.py
import random

MEAN = .040                                                        # s until another copy hears of a sale (as in stale.py)

def sold(rate, trials=40_000):
    """Returns two shares of the runs, the next buyer gets it too and anybody else does, and the mean number sold."""
    at_once = twice = total = 0
    for _ in range(trials):
        knows = [0.0 if i == 0 else random.expovariate(1 / MEAN) for i in range(4)]   # when each copy hears of a sale
        t, n, first = 0.0, 1, True
        while t < max(knows):
            t += random.expovariate(rate)
            i = random.randrange(4)
            if t < knows[i]:                                       # it hasn't heard: sold again
                n += 1
                at_once += first
                knows = [t if j == i else min(k, t + random.expovariate(1 / MEAN)) for j, k in enumerate(knows)]
            first = False
        twice += n > 1
        total += n
    return at_once / trials, twice / trials, total / trials

if __name__ == "__main__":
    random.seed(7)
    print("buyers            next buyer gets it too    sold twice    teapots sold")
    print("                  formula     simulated     or more       on average")
    for name, rate in [("1 a minute", 1 / 60), ("1 a second", 1), ("50 a second", 50), ("1,000 a second", 1000)]:
        formula = 3 / 4 * rate * MEAN / (1 + rate * MEAN)
        share, twice, mean = sold(rate)
        assert abs(formula - share) < .01
        assert abs(1 - (1 / (1 + rate / 4 * MEAN)) ** 3 - twice) < .01   # none of the other three copies has a buyer in time
        print(f"{name:<16} {formula:8.2%}    {share:8.2%}      {twice:7.2%}        {mean:6.2f}")
