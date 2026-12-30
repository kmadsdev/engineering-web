"""How many double orders does a lost answer make? Run: python3 loss.py          (a simulation and its formula)"""
import random

def day(orders, in_, out, rule, rng, tries=50):
    """in_, out: share of requests and of answers that get lost. Returns double orders, customers without one, customers who don't know."""
    double = without = unknown = 0
    for _ in range(orders):
        stored = 0
        for attempt in range(tries):
            answered = False
            if rng.random() >= in_:                          # the request arrives
                stored += 1 if rule != "own number" else stored == 0
                answered = rng.random() >= out               # and the answer comes back
            if answered or rule == "never again":
                break
        double += max(0, stored - 1)
        without += stored == 0
        unknown += not answered
    return double, without, unknown

if __name__ == "__main__":
    rng, N = random.Random(58204), 200_000
    print("per 1,000 orders, 2 % of the requests and 2 % of the answers get lost (200,000 simulated)")
    print(f"{'rule':14}{'double orders':>15}{'no order':>10}{'customer does not know':>24}")
    for rule in ("never again", "send again", "own number"):
        d, w, u = (x * 1000 / N for x in day(N, .02, .02, rule, rng))
        print(f"{rule:14}{d:15.1f}{w:10.1f}{u:24.1f}")
    print("\ndouble orders per 1,000 with \"send again\", by what gets lost")
    print(f"{'requests lost':>14}{'answers lost':>14}{'simulated':>11}{'1000 b/(1-b)':>14}")
    for a, b in ((.0, .02), (.02, .02), (.2, .02), (.02, .0), (.02, .01), (.02, .05), (.02, .10)):
        got, formula = day(N, a, b, "send again", rng)[0] * 1000 / N, 1000 * b / (1 - b)
        print(f"{a:13.0%} {b:13.0%} {got:10.1f}{formula:14.1f}")
        assert abs(got - formula) < 1.5
    days = sorted(day(1000, .02, .02, "send again", rng)[0] for _ in range(1000))
    print(f"\n1,000 days with 1,000 orders each: the middle day has {days[500]} double orders, 9 of 10 days between {days[50]} and {days[949]}")
