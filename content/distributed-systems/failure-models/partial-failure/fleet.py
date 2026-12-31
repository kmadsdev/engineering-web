# The sums of the page: silent calls behind one page view, and broken machines in a fleet. Run: python3 fleet.py
from math import exp, log

P = 1 / 10_000                               # one call in 10,000 stays without an answer
print("calls  at least one is silent")
for n in (1, 10, 100, 1_000, 10_000):
    print(f"{n:6,}  {100 * (1 - (1 - P) ** n):8.2f} %")
half = log(0.5) / log(1 - P)
print(f"even odds at {half:,.0f} calls")
assert abs(100 * (1 - 0.9999 ** 100) - 0.995) < 0.001

print()
for name, count, rate in (("servers", 10_000, 0.05), ("disks", 20_000, 0.0130)):
    year = count * rate
    day = year / 365
    print(f"{count:,} {name} x {100 * rate:.2f} % = {year:,.0f} a year = {day:.2f} a day, a quiet day in {1 / exp(-day):.1f}")
both = (500 + 260) / 365
print(f"together {both:.2f} a day, so {100 * exp(-both):.0f} % of all days are quiet")

print()
print("servers  days on which something breaks")
for n in (100, 1_000, 10_000):               # each server brings two disks: 0.05 + 2 x 0.013 = 0.076 a year
    print(f"{n:7,}  {100 * (1 - exp(-n * 0.076 / 365)):5.1f} %")
