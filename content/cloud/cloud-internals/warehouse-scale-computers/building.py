"""The tables of the page for WSC-1. Run: python3 building.py [failures|days|network|heat|power|money|spare|slow]"""
import sys

SERVERS, RACKS, PER_RACK, WATT = 56_000, 1_400, 40, 500
SPEC = [(0, 138), (10, 297), (20, 367), (30, 438), (40, 515), (50, 593),
        (60, 661), (70, 710), (80, 771), (90, 812), (100, 861)]         # one server, source in the text


def failures():
    print("part            in WSC-1   a year     fail   one every")
    for name, n, rate in (("server", SERVERS, .05), ("hard disk", 100_000, .0130), ("rack switch", RACKS, .039)):
        year = n * rate
        print(f"{name:<14}{n:>10,}{rate:>9.1%}{year:>9,.0f}{8760 / year:>10.1f} h")
    print(f"in repair, 2 days each: {SERVERS * .05 / 365 * 2:.0f} servers")
    print(f"copy 24 TB: {24e12 / 250e6 / 3600:.1f} h to one disk, {24e12 / (1000 * 25e6) / 60:.0f} min to 1,000 disks")


def days():
    print(f"7,219 disks, 648,002 drive days: {648_002 / 7219:.0f} days each, {18 / 648_002 * 365:.2%} a year")


def network():
    down, up = PER_RACK * 100, 4 * 400
    print(f"rack: {down:,} Gbit/s to its servers, {up:,} Gbit/s to the building, {down / up:.1f} to 1")
    print(f"if all send out of the rack: {up / PER_RACK:.0f} Gbit/s per server")
    racks_per_block, mid, top = 32, 4 * -(-RACKS // 32), 4 * 32
    print(f"switches: {RACKS:,} in racks + {mid} in the middle + {top} at the top = {RACKS + mid + top:,}")
    links = RACKS * 4 + mid * 32
    print(f"links between switches: {RACKS * 4:,} + {mid * 32:,} = {links:,}, at 100 m each {links * .1:,.0f} km")
    print(f"half of the building to the other half: {mid * 32 / 2 * 400 / 1e6:.2f} Pbit/s")
    for name, gbit in (("own memory", 307.2 * 8), ("same rack", 100), ("other rack, all busy", up / PER_RACK)):
        print(f"1 TB over {name:<22}{8000 / gbit:>6.1f} s")


def heat():
    air = 25_000 * 1.2 * 1.005 / 1000
    steel, water = RACKS * 1000 * .5 / 1000, 100_000 * 4.19 / 1000
    total = air + steel + water
    print(f"to warm by one degree: air {air:.0f} MJ, racks {steel:.0f} MJ, water {water:.0f} MJ, all {total:,.0f} MJ")
    print(f"28 MW: air alone {28 / air:.2f} degrees a second, all together {28 / total * 60:.2f} a minute")
    print(f"from 25 to 40 degrees: {15 * air / 28:.0f} s with air alone, {15 * total / 28 / 60:.1f} min with all")


def power():
    print("load   watts   share of full power   work per watt")
    for load, w in SPEC:
        print(f"{load:>3}%{w:>8}{w / 861:>15.0%}{load / 100 / (w / 861):>19.0%}")
    print(f"ten at 10 %: {10 * 297:,} W. One at 100 %, nine idle: {861 + 9 * 138:,} W")
    print(f"never above 72 %: {1 / .72:.2f} times the servers = {SERVERS / .72:,.0f}")


def costs(servers=SERVERS, price=8000, life=6, used=1.0):
    mw = servers * WATT / 1e6
    return {"servers": servers * price / life / 1e6, "building": mw * 12 / 15,
            "repairs": servers * price * .05 / 1e6, "running the building": mw * .05 * 12,
            "electricity": mw * .75 * 1.15 * 8760 * .07 / 1000, "network": servers * 1000 / life / 1e6}


def money():
    year = costs()
    total = sum(year.values())
    for name, m in year.items():
        print(f"{name:<22}{m:>7.1f} M$ a year{m / total:>7.0%}")
    print(f"{'together':<22}{total:>7.1f} M$ a year = {total * 1e6 / SERVERS / 12:.0f} $ per server and month")
    for used in (.25, .5, .75):
        print(f"one core hour of real work at {used:.0%} use: {total * 1e6 / (SERVERS * 32 * 8760) / used * 100:.1f} cents")
    fewer = SERVERS * (1 - 50 / 51)
    print(f"51 % use instead of 50 %: {fewer:,.0f} servers fewer = {total - sum(costs(SERVERS - fewer).values()):.1f} M$ a year")


def spare():
    print("a server with 32 cores and 256 GiB     cores   memory used")
    for name, a, b in (("4 of (8 cores, 16 GiB)", 4, 0), ("4 of (2 cores, 64 GiB)", 0, 4), ("3 of each", 3, 3)):
        print(f"{name:<36}{(8 * a + 2 * b) / 32:>8.0%}{(16 * a + 64 * b) / 256:>14.0%}")


def slow():
    print("asked     1 in 100 slow   1 in 1,000   1 in 10,000   1 in 100, asked twice")
    for n in (1, 10, 100, 900, 2000):
        print(f"{n:>5}" + "".join(f"{1 - (1 - q) ** n:>14.1%}" for q in (.01, .001, .0001, .01 ** 2)))


if __name__ == "__main__":
    for name in sys.argv[1:] or ["failures", "days", "network", "heat", "power", "money", "spare", "slow"]:
        globals()[name]()
    assert abs(56_000 * .05 / 365 - 7.67) < .01 and abs(28 * 12 / 15 - 22.4) < 1e-9 and abs(1 - .99 ** 100 - .634) < .001
