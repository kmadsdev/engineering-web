# An average month isn't every month: 100,000 simulated months per design. Run: python3 months.py
import random, sys
sys.path.insert(0, "build")
from step2 import percentile
from step4 import DESIGNS, cost, minutes, outages
def month(d, rnd, part=1):                                    # outages come at random, their lengths vary around the mean
    total = 0.0
    for kind, times, long in outages(d):
        long *= part if kind == "bad release" else 1
        t = rnd.expovariate(times / 12)
        while t < 1:
            total += rnd.expovariate(1 / long)
            t += rnd.expovariate(times / 12)
    return total
if __name__ == "__main__":
    print("design  $/month  mean  p50   p90    p99   within 21.6  within 4.32")
    for d in DESIGNS:
        rnd = random.Random(5)
        m = sorted(month(d, rnd) for _ in range(100_000))
        assert abs(sum(m) / len(m) - minutes(d)) < 0.05 * minutes(d)      # the simulation agrees with the sum by hand
        print(f"{d[0][0]} {cost(d):13,.0f} {minutes(d):5.1f} {percentile(m, 50):4.1f} {percentile(m, 90):5.1f} {percentile(m, 99):6.1f}"
              f" {sum(x <= 21.6 for x in m) / 1000:10.1f} % {sum(x <= 4.32 for x in m) / 1000:9.1f} %")
        if d[0][0] == "C":
            curve = [percentile(m, p) for p in range(1, 100)]
    hand = sum(t * long * (0.1 if kind == "bad release" else 1) for kind, t, long in outages(DESIGNS[2])) / 12
    rnd = random.Random(5)
    m = [month(DESIGNS[2], rnd, 0.1) for _ in range(100_000)]
    print(f"C, but a release goes to a tenth first: mean {hand:.1f}, within 21.6 in {sum(x <= 21.6 for x in m) / 1000:.1f} % of the months")
    print("C, minutes down of the 1st to the 99th of 100 months:\n" + " ".join(f"{x:.1f}" for x in curve))
