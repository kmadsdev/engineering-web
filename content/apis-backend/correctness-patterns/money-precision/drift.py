# The sum of all rounding errors over 1,000 payments, for three rules. Run: python3 drift.py
import random
def fee(amount, rule):                                  # 2.9 % in cents, integers only
    q, r = divmod(amount * 29, 1000)
    return q + {"cut": 0, "half up": 2 * r >= 1000, "half even": 2 * r > 1000 or (2 * r == 1000 and q % 2)}[rule]

def course(rule, n=1000, seed=14):                      # drift in cents after 1, 2, 3 ... n payments
    rnd, drift, out = random.Random(seed), 0, [0.0]
    for _ in range(n):
        amount = sum(rnd.randrange(1, 100) * 100 + rnd.choice([90, 95, 99, 0, 50]) for _ in range(3))
        drift += fee(amount, rule) * 1000 - amount * 29
        out.append(drift / 1000)
    return out

if __name__ == "__main__":
    rules = {r: course(r) for r in ("cut", "half up", "half even")}
    print("payments " + "".join(f"{r:>12}" for r in rules) + "   (drift in cents)")
    for n in (1, 10, 100, 500, 1000):
        print(f"{n:8} " + "".join(f"{c[n]:12.1f}" for c in rules.values()))
    ends = sorted(course("half even", seed=s)[-1] for s in range(200))
    print(f"half even, 200 other days: between {ends[10]:.0f} and {ends[-11]:.0f} cents on 180 of them")
