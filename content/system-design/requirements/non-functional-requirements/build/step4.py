# Step 4: five designs against the targets. Run: python3 step4.py [availability in %] [cents per order]
import random, sys
from step2 import order_ms, percentile

#          name                            machines databases copies hours extra_ms lost      zones regions
DESIGNS = [("A one zone, backup each night",     40,  1, 0,  20,  0.0, 1_000_000, 1, 1),
           ("B two zones, copy follows",         52,  2, 1,  60,  0.0,       185, 2, 1),
           ("C three zones, commit waits",       40,  3, 2,  60,  0.6,         0, 3, 1),
           ("D three regions, 12 ms apart",      70,  9, 2, 320, 12.0,         0, 9, 3),
           ("E three regions, across oceans",    70,  9, 2, 320, 90.0,         0, 9, 3)]
ORDERS = 30_000_000                                                # a month

def cost(d):                                                       # dollars a month
    _, machines, databases, copies, hours, *_ = d
    log_gb = 8e6 * 730 * 3600 / 1e9                                # 8 MB/s of changes to each copy
    return machines * 0.192 * 730 + databases * (0.384 * 730 + 2000 * 0.08) + 2000 * 0.023 + copies * log_gb * 0.02 + hours * 100

def outages(d):                                                    # kind, times a year, minutes that all orders fail
    zones, regions = d[-2:]
    return [("bad release", 6, 10 / regions), ("neighbor down", 4, 15 / regions),
            ("database dies", 1, 240 if zones == 1 else 1.5), ("database patched", 4, 20 if zones == 1 else 1.5),
            ("zone gone", 0.2, 240 if zones == 1 else 2), ("region in trouble", 0.25, 180 if regions == 1 else 2)]

def minutes(d):                                                    # expected minutes down in an average month
    return sum(times * long for _, times, long in outages(d)) / 12

def speed(d, n=50_000):
    rnd = random.Random(11)
    return percentile([order_ms(rnd, d[5], rnd.random() < 0.004) for _ in range(n)], 99)

if __name__ == "__main__":
    up, cents = (float(a) for a in (sys.argv[1:] + ["99.95", "0.10"][len(sys.argv) - 1:]))
    print(f"targets: 300 ms, {up} % = {43200 * (100 - up) / 100:.1f} min, 0 lost, {cents} cents\n{'':32s}p99 ms  min down      lost   cents")
    left = []
    for d in DESIGNS:
        got = speed(d), minutes(d), d[6], 100 * cost(d) / ORDERS
        bad = [g > t for g, t in zip(got, (300, 43200 * (100 - up) / 100, 0, cents))]
        print(f"{d[0]:32s}" + "".join(f"{g:{w}}{'x' if b else ' '}" for g, w, b in zip(got, ("6.0f", "9.1f", "10,d", "7.3f"), bad)))
        left += [] if any(bad) else [(cost(d), d[0])]
    print("left:", f"{min(left)[1]}, ${min(left)[0]:,.0f} a month" if left else "nobody")
