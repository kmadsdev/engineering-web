# Five rounding rules and two ways to split a discount, on a million orders. Run: python3 rounding_lab.py
import random
random.seed(14)
ENDINGS = [90, 95, 99, 0, 50]                       # how shop prices end

def div(n, d, rule):                                # n / d for positive integers, without a float
    q, r = divmod(n, d)
    if rule == "down": return q
    if rule == "up": return q + (r > 0)
    if 2 * r != d: return q + (2 * r > d)           # not a tie: all half rules agree
    return q + {"half up": 1, "half down": 0, "half even": q % 2}[rule]

def largest_remainder(total, weights):
    s = sum(weights)
    parts = [total * w // s for w in weights]
    order = sorted(range(len(weights)), key=lambda i: (-(total * weights[i] % s), i))
    for i in order[:total - sum(parts)]: parts[i] += 1
    return parts

print("10.00 over 49.90, 65.00, 15.00:", largest_remainder(1000, [4990, 6500, 1500]))
orders = [[random.randrange(1, 100) * 100 + random.choice(ENDINGS) for _ in range(3)] for _ in range(1_000_000)]
sums = [sum(o) for o in orders]
exact = sum(sums) * 29                              # fee of 2.9 % in thousandths of a cent
print(f"fees before rounding {exact / 100_000:,.2f} EUR, exact ties {sum(s * 29 % 1000 == 500 for s in sums):,}")
for rule in ("down", "half down", "half even", "half up", "up"):
    drift = sum(div(s * 29, 1000, rule) for s in sums) * 1000 - exact
    print(f"  {rule:9} {drift / 100_000:+12,.2f} EUR")

off = {-1: 0, 0: 0, 1: 0}
for o, s in zip(orders, sums):                      # 10.00 EUR of discount, each part rounded alone
    off[sum(div(1000 * w, s, "half up") for w in o) - 1000] += 1
print("discount, parts rounded alone:", {f"{k:+d} cent": f"{v:,}" for k, v in off.items()})
print("discount, largest remainder: ", sum(sum(largest_remainder(1000, o)) != 1000 for o in orders), "orders wrong")
