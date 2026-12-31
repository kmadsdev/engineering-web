# How many IPv4 routes the internet had, and when four limits were passed. Data: growth.tsv, from bgp.potaroo.net.
# Run: python3 growth.py
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def load():
    rows = [line.rstrip("\n").split("\t") for line in open(os.path.join(HERE, "growth.tsv")) if line[0] != "#"]
    return [(when, int(routes)) for when, routes in rows]


if __name__ == "__main__":
    rows = load()
    for year in (1994, 2004, 2014, 2024):
        when, routes = next(r for r in rows if r[0] >= f"{year}-07")
        print(f"{when[:10]}  {routes:9,} routes")
    print(f"{rows[-1][0][:10]}  {rows[-1][1]:9,} routes")
    for limit in (512000, 524288, 1000000, 1048576):
        print(f"{limit:9,} first seen on {next(r[0] for r in rows if r[1] >= limit)} UTC")
    a, b = (next(r for r in rows if r[0] >= day) for day in ("2025-07", "2026-07"))
    print(f"growth in a year: {b[1] - a[1]:,} routes = {100 * (b[1] / a[1] - 1):.1f} %")
    day = [r[1] for r in rows if r[0].startswith("2014-08-12")]
    print(f"on 12 August 2014, read once an hour: {min(day):,} to {max(day):,}")
