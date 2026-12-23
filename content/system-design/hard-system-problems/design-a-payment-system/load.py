# The sums of the page: python3 load.py errors | cost | size | cases
import sys
DAY, MEAN = 10_000_000, 45.0
def errors():
    print(f"{DAY / 86_400:.1f} payments a second on average, {DAY * MEAN / 1e6:.0f} M EUR a day")
    print("share wrong   wrong a day   EUR a day   clerks at 60 cases a day")
    for share in (0.01, 0.001, 0.0001, 0.00001, 0.000001):
        wrong = DAY * share
        print(f"{share:>10.4%} {wrong:>13,.0f} {wrong * MEAN:>11,.0f} {wrong / 60:>26,.1f}")
    assert round(DAY * 0.0001) == 1_000
def cost(amount=42.90):
    groups = {"EU credit": (0.003, 0, 0.015, 0.25), "US debit, large bank": (0.0005, 0.21, 0.029, 0.30),
              "US debit, small bank": (0.0165, 0.15, 0.029, 0.30)}
    machines = 100_000 / (DAY * 30.4)
    print("card                  shop pays  card's bank  network  acquirer  machines  left")
    for name, (rate, fixed, price, plus) in groups.items():
        parts = amount * rate + fixed, amount * 0.0015, 0.02, machines
        pays = amount * price + plus
        print(f"{name:21} {pays:9.3f} {parts[0]:12.3f} {parts[1]:8.3f} {parts[2]:9.3f} {parts[3]:9.4f} {pays - sum(parts):5.2f}")
    assert round(42.90 * 0.003, 4) == 0.1287
def size():
    peak = 1_200
    print(f"connections if the call stands inside the transaction: {peak * 0.8:,.0f}")
    print(f"connections if three short transactions stand around it: {peak * 3 * 0.005:,.0f}")
    print(f"in fog, 30 s each: {peak * 30:,} inside, {peak * 3 * 0.005:,.0f} outside")
    print(f"6 digits repeat after {1e6 / (peak / 3):,.0f} s at {peak / 3:.0f} calls/s per bank")
    print(f"a minute offline: {DAY / 1440:,.0f} payments, {DAY / 1440 * MEAN:,.0f} EUR on average, {peak * 60 * MEAN:,.0f} EUR at the peak")
    print(f"unknown a day: {DAY / 1000:,.0f}, paid by the bank: {DAY / 2000:,.0f} = {DAY / 2000 * MEAN:,.0f} EUR")
    big = 1e9 / 86_400
    ratio = peak / (DAY / 86_400)
    print(f"1 billion a day: {big:,.0f}/s, peak x {ratio:.1f} = {big * ratio:,.0f}/s, at 2,000/s each {big * ratio / 2000:.0f} databases")
    print(f"a shop with 20 % of it: {0.2 * big * ratio:,.0f}/s = {0.2 * big * ratio / 2000:.0f} databases for itself")
    print(f"one row takes 1 / 5 ms = {1 / 0.005:.0f} changes/s, so this shop's balance needs {0.2 * big * ratio * 0.005:.0f} parts")
def cases():
    print(f"Visa: {5.2 / 51.2:.1%} of 51.2 M failed. UK by time: (60 min x 35 % + 550 min x 7 %) / 610 = {(60 * 35 + 550 * 7) / 610:.1f} %")
    print(f"UK by transactions: 2.4 of 27.6 M = {2.4 / 27.6:.1%}, equal if the 60 minutes had {(2.4 / 27.6 - 0.07) / 0.28:.1%} of them and not {60 / 610:.1%}")
    print(f"Stripe: {27} + {93} = {27 + 93} minutes. Peak 2025: {152_000 / 60:,.0f}/s, mean of four days {578e6 / 4 / 86_400:,.0f}/s")
    print(f"Visa 2026: {355e9 / 365 / 1e6:,.0f} M a day = {355e9 / 365 / 86_400:,.0f}/s")
{"errors": errors, "cost": cost, "size": size, "cases": cases}[sys.argv[1]]()
