# Mare in 2022, one program: which part leaves first?  Run: python3 mare.py
# All values are set. A line of CHANGES: these modules, this many changes in a year.
CHANGES = {"catalog": 420, "search": 160, "basket": 110, "checkout": 190, "payments": 120, "shipping": 170,
           "returns": 90, "stock": 110, "catalog search": 130, "basket checkout": 120, "shipping returns": 95,
           "checkout payments": 45, "checkout stock": 40, "shipping stock": 30, "checkout shipping": 25,
           "returns payments": 15, "catalog search basket checkout payments shipping returns stock": 30}
CALLS = {"catalog search": 400, "catalog stock": 900, "basket catalog": 60, "checkout basket": 10, "checkout catalog": 10,
         "checkout stock": 10, "checkout payments": 10, "checkout shipping": 10, "shipping stock": 10,
         "returns shipping": 1, "returns payments": 1, "returns stock": 1}             # per second at the peak
# "A canceled order is never shipped" also spans two parts, but shipping alone can decide it, so no cut tears it.
RULES = {"an order has its goods": "checkout stock", "a basket becomes one order": "basket checkout"}
CANDIDATES = ["catalog search", "shipping returns", "basket checkout", "payments", "stock", "search"]

def split(table, parts):
    """What stays inside the candidate, and what crosses its border."""
    inside = sum(n for k, n in table.items() if set(k.split()) <= parts)
    cross = sum(n for k, n in table.items() if set(k.split()) & parts and not set(k.split()) <= parts)
    return inside, cross

def wait(per_week):
    """Minutes that a change waits for one release pipeline: 30 min each, 1 in 20 needs 120 more, 40 h a week."""
    rate, mean, square = per_week / 2400, 30 + 0.05 * 120, 0.95 * 30 ** 2 + 0.05 * 150 ** 2
    return rate * square / (2 * (1 - rate * mean))

if __name__ == "__main__":
    total = sum(CHANGES.values())
    assert total == 1900 and split(CHANGES, {"shipping", "returns"}) == (355, 100)
    print(f"{total:,} changes a year")
    print("candidate          leave  cross  share  calls/s  torn rules")
    for c in CANDIDATES:
        parts = set(c.split())
        (inside, cross), (_, calls) = split(CHANGES, parts), split(CALLS, parts)
        torn = [r for r, k in RULES.items() if 0 < len(set(k.split()) & parts) < len(k.split())]
        print(f"{c.replace(' ', ' + '):18} {inside:5} {cross:6} {cross / (inside + cross):6.0%} {calls:8}  {', '.join(torn) or 'none'}")
    inside, cross = split(CHANGES, {"shipping", "returns"})
    here, there = total - inside - cross + cross * 3 // 2, inside + cross * 3 // 2     # a crossing change: 3 releases, split evenly
    before, rest, gone = wait(total / 52), wait(here / 52), wait(there / 52)
    saved = (total * before - here * rest - there * gone) / 60
    cost = 52 * 4 + cross * 2 * 0.5
    print(f"\nreleases a year: {total:,} before, then {here:,} in the shop and {there} in delivery")
    print(f"wait for the pipeline: {before:.0f} min before, then {rest:.0f} min and {gone:.0f} min")
    print(f"waiting saved: {saved:.0f} hours a year. Work added: 52 x 4 h care + {cross} x 2 more releases x 0.5 h = {cost:.0f} hours")
