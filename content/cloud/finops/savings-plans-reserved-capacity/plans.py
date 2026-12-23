"""The sums of the page that aren't in build/. Run: python3 plans.py prices | interest | terms | flex | hand | flat | cautious | order | ladder | agreement
Prices of one m6i.xlarge, Linux, US East, from AWS's own price files, and of Azure's D4s v5, both read on December 23, 2026."""
import pathlib
import sys
sys.path.insert(0, str(pathlib.Path(__file__).parent / "build"))
from step1 import best                                                                # noqa: E402
from step3 import OFF, load, month                                                    # noqa: E402

LIST, YEAR = 0.192, 8760
day = [load(h) for h in range(24)]
AWS = {"compute plan, 1 year, nothing upfront": 0.14106, "compute plan, 1 year, all upfront": 0.13166,
       "machine family plan, 1 year, nothing upfront": 0.12701, "machine family plan, 1 year, all upfront": 0.11854,
       "compute plan, 3 years, nothing upfront": 0.09737, "compute plan, 3 years, all upfront": 0.08836,
       "machine family plan, 3 years, nothing upfront": 0.08709, "machine family plan, 3 years, all upfront": 0.07580}
AZURE = {"savings plan, 1 year": 0.1316736, "reservation, 1 year ($1,038)": 1038 / YEAR,
         "savings plan, 3 years": 0.0883584, "reservation, 3 years ($1,993)": 1993 / YEAR / 3}

def prices():
    for cloud, rows in (("AWS m6i.xlarge", AWS), ("Azure D4s v5", AZURE)):
        print(f"{cloud}, list {LIST}")
        for name, rate in rows.items():
            print(f"  {name:46} {rate:.5f}  {1 - rate / LIST:5.1%} off  used in {rate / LIST:5.1%} of the hours")

def interest():
    """The yearly rate at which paying at the end of each month costs as much as paying it all today."""
    for years, late, now in ((1, 0.14106, 0.13166), (3, 0.09737, 0.08836)):
        monthly, today = late * 730, now * YEAR * years
        low, high = 0.0, 0.1
        for _ in range(60):
            rate = (low + high) / 2
            worth = sum(monthly / (1 + rate) ** m for m in range(1, 12 * years + 1))
            low, high = (rate, high) if worth > today else (low, rate)
        print(f"{years} year: {today:,.2f} today, or {12 * years} x {monthly:.2f} = {monthly * 12 * years:,.2f}. "
              f"Saves {1 - now / late:.1%}, interest {rate * 12:.1%} a year")

def terms():
    """Three years at 46 % off, or one-year promises at 28 % off, if the need ends after some months."""
    print("need ends after   on demand   signed again each year   the same, end known   three years")
    for months in (12, 18, 20, 24, 25, 27, 36):
        full, rest = divmod(months, 12)
        blind = (full + (rest > 0)) * 12 * 0.72
        known = full * 12 * 0.72 + min(rest, 12 * 0.72)      # a short last stretch is bought at list price
        print(f"{months:9} months {months:11.2f} {blind:24.2f} {known:22.2f} {36 * 0.54:13.2f}")
    assert abs(2 * 12 * 0.72 + 2.16 - 36 * 0.54) < 1e-9      # by hand: 24 + 2.16 months

def flex():
    """What the freedom to change the machine family costs, and what a month without it costs after a change."""
    more, left = (0.14106 - 0.12701) * YEAR, LIST * 730          # a year, and a month of a new machine at list price
    print(f"freedom costs {more:.2f} a year, a month at list price {left:.2f}: {more / left:.1f} months")

def hand():
    print("vCPU no.   runs in   promised   bought by the hour")
    for number in (6000, 7299, 8000, 12000):
        hours = sum(now >= number for now in day)
        print(f"{number:8,} {hours:3} of 24 h  {24 * 0.03456:8.4f} {hours * 0.048:12.4f}")

def cautious():
    for share in (1.0, 0.9, 0.8, 1 - OFF):
        level = best(day, share)
        dollars, used, covered = month(level, day)
        print(f"used in {share:4.0%} of the hours: {level:,} vCPU, {used:5.1%} used, {covered:5.1%} covered, saves {month(0, day)[0] - dollars:,.0f}")
    average = sum(day) / 24
    for name, level in (("90 % of the hours, dollars not converted", best(day, 0.9) / (1 - OFF)),
                        ("80 % coverage by the formula", 0.8 * average / (1 - OFF))):
        dollars, used, covered = month(round(level), day)
        print(f"{name}: {level:,.0f} vCPU, {used:5.1%} used, {covered:5.1%} covered, saves {month(0, day)[0] - dollars:,.0f}")

def flat():
    costs = {level: month(level, day)[0] for level in range(0, 20001, 25)}
    least = min(costs.values())
    for part in (0.01, 0.02):
        good = [level for level, dollars in costs.items() if dollars <= least * (1 + part)]
        print(f"at most {part:.0%} above the cheapest bill: {min(good):,} to {max(good):,} vCPU")
    print("costs as much as no promise at all:", f"{max(l for l, d in costs.items() if d <= costs[0]):,} vCPU")

def order():
    small = [round(0.8 * now) for now in day]
    low = best(small, 1 - OFF)
    good, late, wide = (month(level, small)[0] for level in (low, 7500, 12000))
    print(f"first shrink: promise {low:,}, bill {good:,.0f}\nfirst promise: 7,500, bill {late:,.0f}")
    print(f"difference {late - good:,.0f}, with a promise at the average {wide - good:,.0f}")

def ladder():
    """The first year, without any fall: all at once, or a quarter every three months."""
    plain = month(0, day)[0]
    save = {level: plain - month(level, day)[0] for level in (1875, 3750, 5625, 7500)}
    slow = sum(3 * value for value in save.values())
    print("saved per month with 1, 2, 3 and 4 parts:", *(f"{value:,.0f}" for value in save.values()))
    print(f"first year: all at once {12 * save[7500]:,.0f}, a quarter every three months {slow:,.0f}, price of the slow start {12 * save[7500] - slow:,.0f}")

def agreement():
    """A promise for the whole bill: at least $10 M a year, 6 % off everything (set)."""
    print("usage at list price   with 6 % off   paid   without the agreement")
    for usage in (12.0, 10.64, 9.0, 8.51):
        print(f"{usage:14.2f} M {usage * 0.94:14.2f} M {max(10, usage * 0.94):6.2f} M {usage:14.2f} M")
    print(f"still open to saving after the promise for machines: {(12 - 0.741) * 0.94 - 10:.2f} M")
    gain, loss = 12 * 0.06, 10 - 8.51
    print(f"good year {gain:.2f} M better, bad year {loss:.2f} M worse: pays if a bad year is rarer than {gain / (gain + loss):.0%}")

if __name__ == "__main__":
    for name in sys.argv[1:] or ["prices"]:
        globals()[name]()
