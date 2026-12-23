# The sums of this page. Run: python3 money.py prices | gate | size | years | failures | numbers
import csv, math, os, sys

rows = [r for r in csv.reader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "prices.csv"))) if not r[0].startswith("#")][1:]
PRICE = {r[0]: (int(r[1]), int(r[2]), float(r[3])) for r in rows}
near = lambda a, b, share=0.005: abs(a - b) <= share * abs(b)

def amdahl(s, n): return 1 / (s + (1 - s) / n)          # one job, n machines
def gate(s, n): return min(n, 1 / s) if s else n        # many trips, one gate

def random_gate(s, n):                                  # the same trips, but road and gate take random times (mean value analysis)
    line = 0
    for k in range(1, n + 1):
        at_gate = s * (1 + line)                        # whoever arrives finds the line that k - 1 buses make
        rate = k / (1 - s + at_gate)
        line = rate * at_gate
    return rate

def prices():
    base = PRICE["E8s_v6"][2] / 8
    print("size            vCPU  memory GiB   $/hour  $ per vCPU  against E8s")
    for name, (cpu, gib, usd) in PRICE.items():
        print(f"{name:15} {cpu:4} {gib:11,} {usd:8.3f} {usd / cpu:11.4f} {usd / cpu / base:11.2f}x")

def gates():
    print("machines   1 % job   5 % job  10 % job   5 % gate   the same, random times")
    for n in (1, 2, 4, 8, 16, 20, 21, 32, 64, 100, 1000):
        print(f"{n:8} {amdahl(.01, n):9.1f} {amdahl(.05, n):9.1f} {amdahl(.10, n):9.1f} {gate(.05, n):10.0f} {random_gate(.05, n):12.1f}")
    assert near(amdahl(.05, 20), 1 / (0.05 + 0.0475)) and gate(.05, 21) == 20

def size(need=120, own=0.5):                            # cores the shop needs, cores each machine needs for itself
    out = []
    for c in (2, 4, 8, 16, 32, 64, 96, 128):
        n = math.ceil(need / (c - own))
        out.append((c, n, (n + 1) * c, n * own, n * (c - own) - need, c))
    return out

def sizes():
    need = float(sys.argv[2]) if len(sys.argv) > 2 else 120
    print("vCPU  machines + spare  bought  systems  rounded up  spare")
    for c, n, bought, systems, rounding, spare in size(need):
        assert near(bought, need + systems + rounding + spare)
        print(f"{c:4} {n:9} + 1 {bought:12} {systems:8.1f} {rounding:11.1f} {spare:6}")
    print(f"smallest sum near {0.5 + math.sqrt(need * 0.5):.1f} vCPU")

def years():
    total, hours = 0, 8760
    print("year  orders/day  busy at peak  machine      vCPU  2 machines, $ a year")
    for y, name in enumerate(("E8s_v6", "E16s_v6", "E32s_v6", "E64s_v6", "E128s_v6")):
        cpu, _, usd = PRICE[name]
        busy = 4 * 2 ** y
        assert busy / cpu == 0.5
        cost = 2 * usd * hours
        total += cost
        assert cost < 384_000
        print(f"{y:4} {250_000 * 2 ** y:11,} {busy:13} {name:12} {cpu:4} {cost:21,.0f}")
        if y == 2: print(f"years 0 to 2, so far {total:35,.0f}")
    print(f"years 0 to 4 {total:43,.0f}")
    up, out = 2 * PRICE["M416s_6_v3"][2] * hours, 4 * PRICE["E128s_v6"][2] * hours
    print(f"year 5 needs 256 vCPU: 2 x M416s_6_v3 {up:,.0f}, or 2 shards of 2 x E128s_v6 {out:,.0f}: {up / out:.1f} times")
    work = 4 * 6 * 160 * 100
    print(f"cutting it in two: 4 people x 6 months x 160 h x $100 = {work:,}")
    print(f"E192is_v6 at the peak of year 5: {128 / 192:.0%} busy")

def failures():
    print("machines  repairs a year   one every")
    for n in (1, 10, 100, 1000, 10000):
        r = n * 20 / 100 * 12 / 14                      # 20 repairs per 100 machines in 14 months
        print(f"{n:8,} {r:15,.2f}   {365 / r:,.1f} days")

def numbers():
    xids = 2 ** 31 - 3_000_000
    for orders in (1_000_000, 4_000_000):
        print(f"{orders:,} orders a day x 20 = {orders * 20 / 1e6:.0f} M transactions a day: stop after {xids / (orders * 20):.0f} days, forced vacuum after {200e6 / (orders * 20):.1f}")
    print(f"web tier: 9,000 x 8 ms = {9000 * .008:.0f} busy, {9000 * .008 / .6:.0f} at 60 %")
    busy = 9000 * .008 * 116 / 46
    print(f"Black Friday: {busy:.0f} busy, {busy / .6:.0f} at 60 %, {math.ceil(busy / .6 / 7.5)} + 1 servers")
    print(f"one order at the peak: 16 / 116 = {16 / 116 * 1000:.0f} ms of a core")
    print(f"one row, 5 ms locked: {1 / 0.005:.0f} orders a second")

{"prices": prices, "gate": gates, "size": sizes, "years": years, "failures": failures, "numbers": numbers}[(sys.argv + ["prices"])[1]]()
