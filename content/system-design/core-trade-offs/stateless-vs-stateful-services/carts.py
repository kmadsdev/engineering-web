# The numbers of Mare's cart service. Run: python3 carts.py lost | sticky | recover | handover | sums
import math, random, sys
OPEN, BORN, LIFE, WAITERS = 300_000, 3_600_000, 2.0, 24          # carts open, new per day, hours, instances
assert BORN / 24 * LIFE == OPEN                                   # Little's law

def lost(deploys, drain=0.0):                                     # per day, deploys evenly spaced, hours of draining
    return deploys * OPEN * (1 - math.exp(-24 / deploys / LIFE)) * math.exp(-drain / LIFE) if deploys else 0

def simulated(deploys, days=20, scale=100):                       # the same with single carts, 1 of 100
    rnd, gap, t, gone = random.Random(1), 24 / deploys, 0.0, 0
    while t < days * 24:
        t += rnd.expovariate(BORN / 24 / scale)
        if t + rnd.expovariate(1 / LIFE) > (int(t / gap) + 1) * gap: gone += 1
    return gone * scale / days

part = sys.argv[1]
if part == "lost":
    print("deploys a day   memory   5 min of draining   1 hour of draining   store")
    for n in (1, 2, 4, 6, 12, 24):
        hour = f"{lost(n, 1):,.0f}" if 4 * 1 <= 24 / n else "doesn't fit"         # 4 groups, one after the other
        print(f"{n:13} {lost(n):8,.0f} {lost(n, 5 / 60):19,.0f} {hour:>20} {0:7}")
    print(f"6 deploys, single carts simulated: {simulated(6):,.0f}")
    assert abs(simulated(6) / lost(6) - 1) < 0.01
    assert round(OPEN * (1 - math.exp(-2)) / 100) == 2594 and round(6 * 259_400 / 1e4) == 156
elif part == "sticky":
    s = 1 / WAITERS
    print(f"one of 24 answers every request with an error, and its health check says yes")
    print(f"sticky:     {s:.1%} of the visitors get nothing but errors = {OPEN * s:,.0f} of {OPEN:,}")
    print(f"not sticky: {s:.1%} of the clicks fail, for everybody. After a second try {s * s:.2%}")
    print(f"a visitor with 10 clicks sees at least one error: {1 - (1 - s) ** 10:.0%}")
    assert round(300_000 / 24) == 12_500
elif part == "recover":                                           # 20 MB/s of changes keep arriving, 50 MB/s can be replayed
    newest = lambda gb: gb * 1000 / (50 - 20)                     # a log with only the newest value of each name
    both = lambda gb, age: gb + (age * 20 + gb * 20) / (50 - 20)  # copy at 1 GB/s, then the changes since it was made
    print("GB    copy alone   + changes, copy 1 min old   copy 10 min old   log of the newest values")
    for gb in (1, 10, 30, 100): print(f"{gb:<5} {gb:8} s {both(gb, 60):24,.0f} s {both(gb, 600):15,.0f} s {newest(gb):25,.0f} s")
    print(f"all changes of one day, whatever the size: {86400 * 20 / 30 / 3600:.0f} hours")
    assert round(newest(30)) == 1000 and 30 + (1200 + 600) / 30 == both(30, 60) == 90
elif part == "sums":                                              # the sums by hand of the page
    def show(what, value, unit, expected):
        assert abs(value - expected) <= abs(expected) * 0.005, what
        print(f"{what:58} {value:10,.1f} {unit}")
    show("reads on their way at a time, 9,000/s of 0.25 ms", 9000 * 0.00025, "", 2.25)
    show("carts in the store, 1 KB each", OPEN * 1 / 1000, "MB", 300)
    show("writes per second, 5 changes per cart", BORN * 5 / 86400, "/s", 208)
    show("a store that's up 99.95 % is away per 30 days", 0.0005 * 30 * 1440, "min", 21.6)
    show("500 things in a game, read and written one by one", 500 * 2 * 0.25, "ms", 250)
    show("one tick of that game", 1000 / 60, "ms", 16.7)
    show("a steak must be turned every", 120 / 11, "s", 10.9)
    show("a deploy in 4 groups with 1 hour of draining each", 4 * 1, "h", 4)
    show("30 GB at 1 GB/s", 30, "s", 30)
    show("Figma's changes, 2.2 billion a day", 2.2e9 / 86400, "/s", 25_463)
    show("carts nobody buys, kept for a day, 1 KB each", 2.6e6 / 1e6, "GB", 2.6)
    show("kept for two weeks", 2.6e6 * 14 / 1e6, "GB", 36.4)
    show("pause with single changes at 50 MB/s, 8 rounds", 30_000 * (20 / 50) ** 8, "ms", 19.7)
else:
    left = 30_000.0                                               # MB. Blocks are copied at 1,000 MB/s, 20 MB/s of them change
    for n in range(1, 5):
        print(f"round {n}: {left:12,.2f} MB in {left / 1000 * 1000:10,.2f} ms")
        left = left / 1000 * 20
    assert abs(30_000 * 0.02 ** 2 - 12) < 1e-9
