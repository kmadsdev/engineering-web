# Step 2: find the loss, repair it, and compare three ways to form lines.
# Run: python3 step2.py 40        python3 step2.py 40-49        python3 step2.py 40 200
import sys
from step1 import ONE_WAY, PACE, PICTURES, TOTAL, hand_out, picture
from typed import numbers

RTT = 2 * ONE_WAY
# name: (which connection carries packet n, in which line it waits)
DESIGNS = {"one connection": (lambda n: 0, lambda n: 0),
           "six connections": (picture, picture),
           "streams": (lambda n: 0, picture)}


def arrivals(lost, connection, pace=PACE, again=None):
    """When each packet reaches the phone. A lost one is repaired by its own connection. again[n]: lost repairs."""
    first = {n: n * pace + ONE_WAY for n in range(1, TOTAL + 1)}
    arrived = dict(first)
    for n in lost:
        later = [m for m in range(n + 1, min(TOTAL, n + 200) + 1) if connection(m) == connection(n) and m not in lost][:3]
        if len(later) == 3:                           # three later ones have overtaken it
            noticed = first[later[2]] + ONE_WAY
        elif later:                                   # fewer: a quarter of a round trip of patience
            noticed = first[later[0]] + ONE_WAY + RTT / 4
        else:                                         # none: silence, and a probe after two round trips
            before = [m for m in range(1, n) if connection(m) == connection(n) and m not in lost]
            noticed = (first[before[-1]] if before else ONE_WAY) + ONE_WAY + 2 * RTT
        arrived[n] = noticed + ONE_WAY + 2 * RTT * (again or {}).get(n, 0)
    return arrived


def done(handed, content=picture):
    """When is each picture complete?"""
    times = {}
    for n, t in handed.items():
        p = content(n)
        times[p] = max(times.get(p, 0), t)
    return [times[p] for p in range(1, PICTURES + 1)]


if __name__ == "__main__":
    lost = numbers(sys.argv[1:] or ["40"])
    print("                   picture complete at (ms)                      packets that")
    print("                      1      2      3      4      5      6       had to wait")
    for name, (connection, line) in [("nothing lost", DESIGNS["streams"])] + list(DESIGNS.items()):
        arrived = arrivals(set() if name == "nothing lost" else lost, connection)
        handed = hand_out(arrived, line)
        waiting = sum(handed[n] > arrived[n] for n in arrived)
        print(f"{name:16}", *(f"{t:6.1f}" for t in done(handed)), f"{waiting:12}")
