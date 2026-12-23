"""Every computed table of the page. Run: python3 zones.py   Each sum that the text does by hand has an assert."""
from math import asin, cos, radians, sin, sqrt
US_PER_KM = 4.9                                    # light in glass: c / 1.468
VCPU_MONTH = 0.048 * 730                           # $ per vCPU and month
NEED, PEAK = 12_000, 20_000                        # vCPU: average and peak
BILL = NEED * VCPU_MONTH                           # $ per month
REVENUE = 50e6 * 0.25 / 730                        # $ per average hour
FLUSH = 0.9
# city pairs, latitude and longitude; ms = median round trip between Azure regions, July 2026, first region to second
CITY = {"Virginia": (37.5, -78.5), "Iowa": (41.6, -93.6), "California": (37.8, -122.4), "Ireland": (53.3, -6.3), "Amsterdam": (52.4, 4.9),
        "London": (51.5, -0.1), "Frankfurt": (50.1, 8.7), "Paris": (48.9, 2.35), "Tokyo": (35.7, 139.7), "Sydney": (-33.9, 151.2),
        "Singapore": (1.35, 103.8), "Sao Paulo": (-23.5, -46.6)}
AZURE = [("Amsterdam", "London", 11), ("Frankfurt", "Paris", 12), ("Virginia", "Iowa", 28), ("Virginia", "California", 69),
         ("Tokyo", "Singapore", 72), ("Virginia", "Ireland", 71), ("Virginia", "Sao Paulo", 117), ("Tokyo", "Sydney", 104), ("Virginia", "Tokyo", 162)]
def rtt(km): return 2 * km * US_PER_KM / 1000      # ms
def straight(a, b):                                # km over the surface of the earth
    (p, q), (r, s) = [tuple(map(radians, CITY[x])) for x in (a, b)]
    return 2 * 6371 * asin(sqrt(sin((r - p) / 2) ** 2 + cos(p) * cos(r) * sin((s - q) / 2) ** 2))
def spare(n): return PEAK / (n - 1) * n - PEAK      # vCPU
def commit(round_trip): return FLUSH + round_trip
WAIT = [("one zone", commit(0)), ("another zone, 60 km", commit(rtt(60))), ("next region, 1,000 km", commit(rtt(1000))), ("Virginia to Ireland, 71 ms", commit(71))]
ZONES3 = spare(3) / PEAK * BILL + 2.5e6 * 0.02       # spare that follows the curve, and 2.5 PB between zones
BACKUP = 40_000 * 0.023 + 30_000 * 0.02
COPY_R2 = 16 * VCPU_MONTH + 4_000 * 0.08 + 30_000 * 0.02   # server, disk and the way there
COST = [("one zone", 0), ("three zones", ZONES3), ("+ nightly backup in R2", ZONES3 + BACKUP), ("+ running copy in R2", ZONES3 + BACKUP + COPY_R2), ("two active regions", ZONES3 + BACKUP + BILL)]
if __name__ == "__main__":
    assert round(rtt(60), 3) == 0.588 and round(REVENUE) == 17123 and BILL == 420_480
    print("fiber km   one way us   round trip ms")
    for km in (3, 30, 60, 100, 150, 1000): print(f"{km:8} {km * US_PER_KM:12,.0f} {rtt(km):15.2f}")
    print("\ncities                   km   light alone   measured   factor")
    for a, b, ms in AZURE: print(f"{a + ' - ' + b:22} {straight(a, b):6,.0f} {rtt(straight(a, b)):11.1f} {ms:10} {ms / rtt(straight(a, b)):8.1f}")
    print("\nwaits for                     ms   one after another per second")
    for name, ms in WAIT: print(f"{name:28} {ms:5.1f} {1000 / ms:10,.0f}")
    fixed, either = 1 - 0.99 ** 2, 1 - 0.99 * (1 - 0.01 ** 2)
    assert round(fixed, 4) == 0.0199 and round(either, 4) == 0.0101
    print(f"\nslow commits: one fixed partner {fixed:.2%}, the faster of two {either:.2%}")
    print("\nzones   vCPU per zone   total    spare   $ all day   $ with the curve")
    for n in (2, 3, 4): print(f"{n:5} {PEAK / (n - 1):15,.0f} {PEAK + spare(n):7,.0f} {spare(n) / PEAK:8.0%} {spare(n) * VCPU_MONTH:11,.0f} {spare(n) / PEAK * BILL:12,.0f}")
    assert round(spare(3) * VCPU_MONTH) == 350_400 and round(spare(3) / PEAK * BILL) == 210_240 and round(BACKUP) == 1520 and round(ZONES3) == 260_240 and round(COPY_R2) == 1481
    print("\ndesign                        extra $ per month")
    for name, usd in COST: print(f"{name:28} {usd:12,.0f}")
    print("\ncalls   clicks that touch the slow zone")
    for n in (1, 3, 5, 10): print(f"{n:5} {1 - (2 / 3) ** n:8.0%}")
    with_spare = BILL + spare(3) / PEAK * BILL
    assert round(with_spare) == 630_720
    print("\nall down h   uptime    credit $   revenue lost $")
    for h in (4 / 60, 1, 8, 24, 48):
        up = 1 - h / 730
        share = 0 if up >= .9999 else .1 if up >= .99 else .3 if up >= .95 else 1
        print(f"{h:10.2f} {up:8.3%} {share * with_spare:11,.0f} {h * REVENUE:12,.0f}")
    day = 50e6 / 730 * 24
    both = 3 * (4 / 8760) ** 2 * 8760 * 3600
    assert round(both) == 20 and round(day / 2) == 821_918
    print(f"\ntwo zones down together, if independent: {both:.0f} s a year. Orders a day {day:,.0f}, half of them {day / 2:,.0f}")
    print(f"orders a second: {50e6 / 730 / 3600:.1f} on average, {50e6 / 730 / 3600 * PEAK / NEED:.1f} at the peak. 40 TB at 2 GB/s: {40_000 / 2 / 3600:.1f} h")
