# The sums of this page. Run: python3 limits.py            everything
#                             python3 limits.py table      one part: table refused ports wait datadog quiet
# FREE is the sample value in AWS's documentation of ethtool, not a limit of any instance.
import sys
FREE, DAY5, V6 = 136_812, 432_000, 350

def table():
    print(f"{'per second':>10} {'60 s':>9} {'350 s':>9}   5 days")
    for rate in (1, 20, 391, 1000, 2280):
        full = FREE / rate
        when = f"{full / 3600:.1f} h" if full >= 3600 else f"{full / 60:.1f} min"
        print(f"{rate:>10,} {rate * 60:>9,} {rate * V6:>9,}   full after {when}")
    assert 20 * 350 == 7_000 and round(FREE / 350) == 391 and FREE // 60 == 2280

def refused():
    print(f"lines that end per second: {FREE:,} / {V6} = {FREE / V6:.0f}")
    for rate in (500, 1000, 2000):
        print(f"{rate:>6,} arrive, {1 - FREE / V6 / rate:.0%} refused")

def ports():
    rule = set(range(32768, 61000))
    for name, low, high in (("Linux", 32768, 60999), ("Windows", 49152, 65535), ("NAT gateway", 1024, 65535)):
        own = range(low, high + 1)
        lost = sum(p not in rule for p in own)
        print(f"{name:<12}{lost:>6,} of {len(own):>6,} = {lost / len(own):.1%} dropped")

def wait():
    seconds = [1] * 4 + [1, 2, 4, 8, 16, 32] + [64]
    print(f"reset       {2 * 306:>6} µs, one round trip")
    print(f"silent drop {sum(seconds):>6} s, {len(seconds) - 1} repeated SYNs on a current Linux")
    assert sum(seconds) == 4 + 63 + 64 == 131

def datadog():
    clients = 600 * 15
    print(f"{clients:,} clients / 0.3 s = {clients / 0.3:,.0f} SYNs per second at most")
    print(f"x 60 s that an unanswered SYN stays = {clients / 0.3 * 60:,.0f} lines on all hosts together")
    print(f"one old address: 90,000 / 90 s x 60 s = {90_000 // 90 * 60:,} lines on one host")

def quiet():
    print(f"{'quiet for':<34}{'350 s':<11}5 days")
    for name, s in (("between two customers", 600), ("night", 36_000), ("weekend", 58 * 3600), ("Friday to Thursday", 130 * 3600)):
        print(f"{name:<22}{s:>8,} s  {'alive' if s < V6 else 'dead':<11}{'alive' if s < DAY5 else 'dead'}")

if __name__ == "__main__":
    for part in sys.argv[1:] or ["table", "refused", "ports", "wait", "datadog", "quiet"]:
        globals()[part]()
