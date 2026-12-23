# Every sum that the page works out by hand. Run: python3 sums.py
import sys
sys.path.insert(0, "build")
from step4 import DESIGNS, cost, minutes, outages
A, B, C, D, E = DESIGNS
month_orders, avg, peak = 30_000_000, 1e6 / 1440, 2800
print("days  minutes allowed at 99.95 %")
for days in (28, 30, 31):
    print(f"{days:4d}  {days * 1440 * 0.0005:.2f}")
print(f"in one piece in a year: {365 * 1440 * 0.0005:.0f} min, per day: {86400 * 0.0005:.0f} s")
allowed = month_orders * 0.0005
print(f"orders: {allowed:,.0f} may fail, {avg:.0f}/min on average = {allowed / avg:.1f} min, at the peak {allowed / peak:.1f} min")
assert abs(allowed / avg - 21.6) < 1e-6
two = 1 - 0.999 ** 2
print(f"two calls at 99.9 %: {100 * two:.4f} % = {month_orders * two:,.0f} orders, {two * month_orders / allowed:.1f} times the allowance")
print(f"with a second try for the half that fails alone: {month_orders * two / 2:,.0f}")
print(f"neighbors in the model: 4 x 15 = 60 min a year = {60 / 12:.0f} a month for both, so {100 - 100 * 2.5 / 43200:.3f} % each")
saved = minutes(C) - minutes(D)
print(f"C {minutes(C):.1f} min, D {minutes(D):.1f} min, saved {saved:.1f} min x {avg:.1f} = {saved * avg:,.0f} orders x $60 = ${saved * avg * 60:,.0f}")
print(f"margin of 10 %: ${saved * avg * 6:,.0f}. D costs ${cost(D) - cost(C):,.0f} more = {100 * (cost(D) - cost(C)) / (saved * avg * 6):.0f} % of it")
def tenth(d):                                                       # minutes a month, if a bad release hits only a tenth
    return sum(t * long * (0.1 if kind == "bad release" else 1) for kind, t, long in outages(d)) / 12
for name, less in (("D as proposed", tenth(C) - minutes(D)), ("D, a tenth first too", tenth(C) - tenth(D))):
    print(f"C with releases to a tenth first {tenth(C):.1f} min, {name}: saves {less:.1f} min = {less * avg:,.0f} orders, 10 % of them ${less * avg * 6:,.0f}")
    assert less * avg * 6 < cost(D) - cost(C)                       # so the nine no longer pays
for d in DESIGNS:
    m = d[1] * 0.192 * 730
    print(f"{d[0][0]}: machines ${m:,.0f}, databases ${d[2] * (0.384 * 730 + 160):,.0f}, backup $46, copies ${d[3] * 8e6 * 730 * 3600 / 1e9 * 0.02:,.0f}, people ${d[4] * 100:,}, together ${cost(d):,.0f}")
busy = 4600 * 0.020
print(f"busy cores {busy:.0f}; at 60 %: {busy / 0.6 / 4:.1f} machines; one zone gone, at 90 %: {busy / 0.9 / 4:.1f} machines must be left")
print("growth of 30 % a year: " + ", ".join(f"{peak * 1.3 ** y:,.0f}" for y in range(4)))
print(f"copy 4 s behind: {4 * 46.3:.0f} orders, 20 ms behind: {0.020 * 46.3:.1f}")
print(f"light: Virginia-Frankfurt 6,549 km x 2 x 5 us = {6549 * 2 * 5 / 1000:.0f} ms; 50 ms reach {50 / 2 / 5 * 1000:,.0f} km")
print(f"village: 30 firefighters x $45,000 + $150,000 = ${30 * 45_000 + 150_000:,} = {1_500_000 / 75_000:.0f} x $75,000, per head of 2,000: $750 against $37.50")
print(f"Black Friday: 11,600 x 0.020 = {11600 * 0.02:.0f} cores / 0.6 / 4 = {11600 * 0.02 / 0.6 / 4:.0f} servers, 57 more for a day ${57 * 24 * 0.192:.0f}, a third gone: {232 / (64 * 4) * 100:.0f} % busy")
print(f"next year: {4600 * 1.3 * 0.02:.0f} cores = {4600 * 1.3 * 0.02 / 0.6 / 4:.1f} servers")
print(f"changes to another region: way ${8e6 * 730 * 3600 / 1e9 * 0.02:.0f}, a week of them kept {8 * 86.4 * 7:,.0f} GB x $0.023 = ${8 * 86.4 * 7 * 0.023:.0f}")
