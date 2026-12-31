# Two switches, one or more cables too many, and broadcasts that never end. Run: python3 storm.py
import heapq
FRAME = 84 * 8 / 1000                             # us that a frame of 64 bytes occupies at 1 Gbit/s, with preamble and gap
HOP = 72 * 8 / 1000 + 0.1 + 2.0                   # us from the first bit on the cable to the next switch's first bit

def run(cables, broadcasts, until, window=None):
    """Returns the arrivals at switch B, the load of one cable direction, and per window (load, frames on the way or waiting)."""
    window = window or until
    free = {}                                     # (side, cable) -> when this direction is free again
    events = [(i * 7.3, 0, "A", -1) for i in range(broadcasts)]
    count = at_b = 0
    sent, waiting = [], []
    while events:
        if events[0][0] >= len(waiting) * window:
            waiting.append(sum(1 for e in events if e[3] >= 0))
        now, _, side, came = heapq.heappop(events)
        if now >= until:
            break
        at_b += side == "B"
        for c in range(cables):
            start = max(now, free.get((side, c), 0.0))
            if c == came or start - now > 100 * FRAME:       # room for 100 waiting frames (set), the rest is dropped
                continue
            free[side, c] = start + FRAME
            count += 1
            if (side, c) == ("A", 0):
                sent.append(start)
            heapq.heappush(events, (start + HOP, count, "B" if side == "A" else "A", c))
    loads = [sum(1 for s in sent if k * window <= s < (k + 1) * window) * FRAME / window for k in range(int(until / window + 0.5))]
    return at_b / until * 1e6, sum(loads) / len(loads), list(zip(loads, waiting))

if __name__ == "__main__":
    full = 1e6 / FRAME
    print(f"one hop {HOP:.3f} us, one frame occupies {FRAME:.3f} us, full wire {full:,.0f} frames/s")
    print("two cables    frames/s for each machine at B   it can take   load of a cable")
    for n in (1, 2, 3, 4, 6, 8, 12):
        rate, load, _ = run(2, n, 20_000)
        print(f"{n:3} broadcasts {rate:18,.0f} {min(rate, full):24,.0f} {load:15.1%}")
    one, share, _ = run(2, 1, 20_000)
    assert abs(one - 1 / HOP * 1e6) < 200 and abs(share - FRAME / (2 * HOP)) < 0.001
    print(f"by hand: a copy is back after 2 x {HOP:.3f} = {2 * HOP:.3f} us, so it passes {1e6 / 2 / HOP:,.0f} times a second")
    print(f"two copies circle: {1e6 / HOP:,.0f}/s at every machine ({FRAME / HOP:.1%} of its cable), one of them in each cable and direction ({FRAME / 2 / HOP:.1%})")
    print("three cables, one broadcast")
    for k, (load, waiting) in enumerate(run(3, 1, 67.2, window=6.72)[2]):
        print(f"from {k * 6.72:5.1f} us  load of a cable {load:6.1%}, {waiting:4} copies on the way or waiting")
