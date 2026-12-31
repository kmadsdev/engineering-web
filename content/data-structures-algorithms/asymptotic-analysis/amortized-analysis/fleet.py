# fleet.py: when do servers that were started together make their tables larger?
# Run: python3 fleet.py
# Left out: callers that try again, load that changes over the day, tables that move step by step.
import math
import random

ROOM = 2 ** 24                  # entries of the table that gets full
RATE = 1_000                    # new entries per second and server
MOVE = 100e-9                   # seconds per entry that moves: one visit to main memory
random.seed(4)


def together(starts, pause):
    """The largest number of servers that stand still at the same moment."""
    events = sorted([(t, 1) for t in starts] + [(t + p, -1) for t, p in zip(starts, pause)])
    now = most = 0
    for _, step in events:
        now += step
        most = max(most, now)
    return most


def clock(seconds):
    return "%d:%02d:%02d" % (seconds // 3600, seconds // 60 % 60, seconds % 60)


def fill(entries):              # time until so many have come by chance (a sum of waits)
    return random.gauss(entries / RATE, math.sqrt(entries) / RATE)


def show(name, count, limit, same_writes=False):
    """One fleet for the times, 200 fleets for the number that stand still at once."""
    mosts = []
    for fleet in range(200):
        limits = [limit() for _ in range(count)]
        times = [fill(limits[0])] * count if same_writes else [fill(n) for n in limits]
        if fleet == 0:
            first, last = clock(min(times)), clock(max(times))
        mosts.append(together(times, [n * MOVE for n in limits]))
    mosts.sort()
    print("%-34s%4d%12s%12s%10d%10d" % (name, count, first, last, mosts[100], mosts[-1]))
    return mosts


print("a table with %d entries is full after %s, its move takes %.2f s" % (ROOM, clock(ROOM / RATE), ROOM * MOVE))
print("%-34s%4s%12s%12s%10s%10s" % ("", "", "first", "last", "at once", "at worst"))
assert show("copies of the same data", 3, lambda: ROOM, same_writes=True)[0] == 3
show("shares of the load, by chance", 60, lambda: ROOM)
show("each grows at 50 to 100 % full", 60, lambda: int(ROOM * random.uniform(0.5, 1)))
