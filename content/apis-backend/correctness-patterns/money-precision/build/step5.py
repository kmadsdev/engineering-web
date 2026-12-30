# Break it: a shop that calculates with floats, and the first order that's wrong. Run: python3 step5.py
import random
from step3 import allocate
random.seed(14)
wrong_sum = wrong_cut = wrong_voucher = 0
first = {}
N = 10_000
for number in range(1, N + 1):
    cents = [random.randrange(1, 100) * 100 + random.choice([90, 95, 99, 0, 50]) for _ in range(3)]
    euros = [c / 100 for c in cents]
    total = euros[0] + euros[1] + euros[2]
    if total != sum(cents) / 100:                       # compared with ==
        wrong_sum += 1; first.setdefault("sum", (number, euros, total))
    if int(total * 100) != sum(cents):                  # cut to cents
        wrong_cut += 1; first.setdefault("cut", (number, euros, int(total * 100)))
    parts = [round(10 * e / total, 2) for e in euros]
    if round(sum(parts), 2) != 10:                      # voucher, each part rounded alone
        wrong_voucher += 1; first.setdefault("voucher", (number, euros, parts))
    assert sum(allocate(1000, cents)) == 1000           # ours: never
for name, count in (("sum", wrong_sum), ("cut", wrong_cut), ("voucher", wrong_voucher)):
    number, euros, got = first[name]
    print(f"{name:8} {count:5} of {N} wrong, first order {number}: {euros} -> {got}")
print(f"allocate     0 of {N} wrong")
