"""Lia's 153 ms and every table computed from them. Run: python3 feed.py"""
import csv, math, os

L1 = 1.0811                                 # ns: 4 cycles of a core with 3.7 GHz
NEAR, FAR = 23.0, 23.0 + 115.0              # ms, there and back: to Sao Paulo, and on to Virginia
def budget(phone):                          # (step, kind, ms)
    return [("Phone to the load balancer and back", "trip", phone), ("Load balancer to a server in the next zone", "trip", 0.6),
            ("Cache: her list of post numbers", "trip", 0.25), ("Cache: 20 posts in one question", "trip", 0.25),
            ("Storage server: the one post not cached", "trip", 0.25), ("Its read from the SSD", "drive", 0.08),
            ("Ranking service", "trip", 0.25), ("Ranking 20 posts", "work", 1.5), ("Waiting for a core and for threads", "queue", 1.92),
            ("Building the answer", "work", 3.5), ("40 KB through 50 Mbit/s", "transfer", 40_000 * 8 / 50e6 * 1000)]
def total(rows): return sum(ms for _, _, ms in rows)
def human(ns):
    s = ns / L1
    for size, unit in ((31_557_600, "years"), (30.44 * 86400, "months"), (86_400, "days"), (3_600, "h"), (60, "min")):
        if s >= size: return f"{s / size:.1f} {unit}"
    return f"{s:.1f} s"

# (place, lat, lon) of ten cloud regions, and the measured round trips between them
CITY = {"East US": ("Virginia", 39.04, -77.49), "West US": ("California", 37.35, -121.95), "Brazil South": ("São Paulo", -23.55, -46.63),
        "Germany West Central": ("Frankfurt", 50.11, 8.68), "UK South": ("London", 51.51, -0.13), "Japan East": ("Tokyo", 35.68, 139.69),
        "Australia East": ("Sydney", -33.87, 151.21), "Southeast Asia": ("Singapore", 1.35, 103.82),
        "South Africa North": ("Johannesburg", -26.2, 28.05), "Central India": ("Pune", 18.52, 73.86)}
def km(a, b):                               # great circle on a sphere of 6,371 km
    (_, p, l), (_, q, m) = CITY[a], CITY[b]
    p, l, q, m = map(math.radians, (p, l, q, m))
    return 6371 * math.acos(math.sin(p) * math.sin(q) + math.cos(p) * math.cos(q) * math.cos(l - m))
def azure():
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "azure.csv"), encoding="utf-8") as f:
        return [(a, b, km(a, b), float(ms)) for a, b, ms in csv.reader(f)]

if __name__ == "__main__":
    for where, phone in (("Virginia", FAR), ("São Paulo", NEAR)):
        rows, all_ = budget(phone), total(budget(phone))
        print(f"\nServers in {where}: {all_:.2f} ms = {human(all_ * 1e6)}")
        for step, kind, ms in rows: print(f"  {step:44} {kind:9} {ms:7.2f} ms {ms / all_:6.1%} {human(ms * 1e6):>12}")
    far, near = total(budget(FAR)), total(budget(NEAR))
    server = far - FAR - 6.4
    assert abs(far - 153) < 1e-9 and abs(near - 38) < 1e-9 and abs(server - 8.6) < 1e-9
    print(f"\nin the server {server:.1f} ms = {human(server * 1e6)}, half the work saves 2.5 ms = {human(2.5e6)}, {2.5 / far:.1%}")
    print("times:", " ".join(f"{t:.2f}" for t in (69, 69.3, 69.55, 69.8, 70.05, 70.13, 70.38, 71.88, 73.8, 77.3, 77.6, 146.6, 153)))
    assert abs(69 + 0.3 + 4 * 0.25 + 0.08 + 1.5 + 1.92 + 3.5 + 0.3 + 69 + 6.4 - far) < 1e-9
    for p, n in ((NEAR, "São Paulo"), (FAR, "Virginia")): print(f"cold open, {n}: 2 trips more and 1 for the window: {total(budget(p)) + 3 * p:.0f} ms")
    assert near + 3 * NEAR == 107 and near + 3 * 8 == 62
    print(f"cold open, São Paulo, greetings 8 ms away: {near + 3 * 8:.0f} ms.  Virginia-São Paulo in vacuum: {2 * 7664 / 299.792:.0f} ms")
    print("\nJoão and Nina, 20 posts:", human(20 * 0.25e6), "against", human(0.25e6))
    print("trips x (trip + work of 0.25 ms) for 200 names, then one question with 5.75 ms of work")
    for n, trip in (("same zone", .25), ("next zone", .75), ("Virginia-Frankfurt", 90)):
        print(f"  {n:20} loop {200 * (trip + .25):9.2f}  10 at once {20 * (trip + .25):8.2f}  pipelined {trip + 200 * .25:7.2f}  one {trip + 5.75:6.2f} ms")
    print("\nroute                      km    floor   measured  ratio   (5 µs per km, both ways)")
    for a, b, d, ms in azure(): print(f"  {CITY[a][0]:12} {CITY[b][0]:13} {d:6.0f} {d / 100:7.0f} {ms:9.0f} {ms / (d / 100):7.1f}")
    print("\nladder:", "  ".join(f"{ns:g} ns = {human(ns)}" for ns in (1.1, 3.8, 13.5, 100, 200, 5e3, 80e3, .25e6, .6e6, 8e6, 23e6, 115e6, 138e6, 200e6)))
    print("1 slow call in 100:", " ".join(f"{n} calls {1 - .99 ** n:.1%}" for n in (1, 5, 20, 61, 100)))
