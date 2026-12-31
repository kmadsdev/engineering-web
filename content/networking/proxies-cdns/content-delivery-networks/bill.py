# Load, price and disk, added up. Run: python3 bill.py load, or price, or disk
import sys


def tiers(gb, steps):
    """steps: (up to this many GB, dollars per GB). Each gigabyte costs what its step says."""
    cost = below = 0
    for top, price in steps:
        cost += max(0, min(gb, top) - below) * price
        below = top
    return cost


END = float("inf")
GATE = [(10_240, .09), (51_200, .085), (153_600, .07), (END, .05)]            # out of a server in Frankfurt, AWS
FRONT = {"Europe": [(10_240, .085), (51_200, .08), (153_600, .06)], "South America": [(10_240, .11), (51_200, .105), (153_600, .09)]}
FRONT_CALLS = {"Europe": 1.20, "South America": 2.20}                         # dollars per million over HTTPS
GIB = 1e9 / 2**30                                                             # Google counts in GiB, 1 GB = 0.931 GiB
GOOGLE = {"Europe": [(10_240, .08), (153_600, .055)], "South America": [(10_240, .09), (153_600, .06)]}
GOOGLE_FILL = {"Europe": .01, "South America": .04}
BUNNY = {"Europe": .01, "South America": .045}
GB, PIECES, MISS = 100_000, 500, .05                                          # a month, million requests, share of bytes


def price():
    left = tiers(GB * MISS, GATE)
    print("100 TB a month to visitors in         Europe   South America")
    rows = {"from the server in Frankfurt": lambda at: tiers(GB, GATE),
            "CloudFront": lambda at: tiers(GB, FRONT[at]) + PIECES * FRONT_CALLS[at],
            "Google Cloud CDN": lambda at: tiers(GB * GIB, GOOGLE[at]) + PIECES * .75 + GB * GIB * MISS * GOOGLE_FILL[at] + left,
            "bunny.net": lambda at: GB * BUNNY[at] + left}
    out = {name: [f(at) for at in ("Europe", "South America")] for name, f in rows.items()}
    for name, (a, b) in out.items():
        print(f"{name:34}${a:9,.0f}     ${b:9,.0f}")
    assert round(tiers(GB, FRONT["Europe"])) == 7075 and round(tiers(GB, GATE)) == 7819
    return out


def load():
    peak = 1000                                                               # Mbit/s of photos.example
    print("from the edges   they pass on   against 95 %")
    rows = []
    for ratio in (0, 90, 93, 95, 97, 99):
        rows.append((ratio, peak * (100 - ratio) / 100))
        print(f"{ratio:12.0f} %  {rows[-1][1]:6.0f} Mbit/s  {rows[-1][1] / 50:9.1f} x")
    return rows


def disk():
    room, drives = 122.88e12, 16
    for name, mean in (("photos of 200 KB", 200_000), ("setting for 8,000 B", 8_000)):
        print(f"{name:20} {room / mean / 1e6:8,.0f} million entries x 10 bytes = {room / mean * 10 / 1e9:5.1f} GB of memory")
    for name, share in (("keep everything", 1), ("second time", .56)):
        day = 100e9 / 8 * .2 * 86400 * share
        print(f"{name:20} {day / 1e12:5.0f} TB written a day = {day / room:.2f} times the whole drive")
    assert room / drives == 7.68e12


if __name__ == "__main__":
    if sys.argv[1:] not in (["load"], ["price"], ["disk"]):
        sys.exit("say: load, price or disk")
    {"load": load, "price": price, "disk": disk}[sys.argv[1]]()
