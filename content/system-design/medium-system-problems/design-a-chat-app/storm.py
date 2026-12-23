# A region dies and its phones call the other gateways, seen from one of them. Run: python3 storm.py
from collections import deque
import random
PHONES, PER_TICK, TICKS = 333_333, 1_000, 10          # 33.3 M phones on 100 gateways, 10,000 logins/s in steps of 0.1 s

def storm(first, patience, again=None, door=None, seconds=300, seed=1):
    """first: phones spread their first call over so many seconds. patience: a phone hangs up after so many seconds.
    again(try): then it waits a random time up to this. door: the gateway refuses if so many are waiting."""
    r = random.Random(seed)
    due = [dict() for _ in range(seconds * TICKS + 1)]                                # tick -> {try: phones}
    def spread(n, t, window, tries):
        slots = max(1, int(window * TICKS)); base, rest = divmod(n, slots)
        extra = set(r.sample(range(slots), rest))
        for i in range(slots):
            k = base + (i in extra)
            if k and t + i < len(due): due[t + i][tries] = due[t + i].get(tries, 0) + k
    spread(PHONES, 0, first, 1)
    line, waiting, back, curve, longest, wasted = deque(), 0, 0, [], 0, 0
    for t in range(seconds * TICKS):
        for call in line:                                                             # who hangs up now?
            if not call[3] and t - call[0] >= patience * TICKS:
                call[3] = True; spread(call[1], t, again(call[2]), call[2] + 1)       # the line can't see it
            elif t - call[0] < patience * TICKS: break
        for tries, n in due[t].items():
            room = n if door is None else min(n, max(0, door - waiting))
            if room: line.append([t, room, tries, False]); waiting += room
            if n > room: spread(n - room, t + 1, again(tries), tries + 1)             # refused at once, costs nothing
        longest = max(longest, waiting); left = PER_TICK
        while left and line:
            call = line[0]; k = min(left, call[1]); left -= k; call[1] -= k; waiting -= k
            if call[3]: wasted += k                                                   # work for somebody who hung up
            else: back += k
            if not call[1]: line.popleft()
        curve.append(back)
    return curve, longest, wasted

double = lambda tries: min(30 * 2 ** (tries - 1), 120)
RUNS = {"all at once, endless patience":    dict(first=0, patience=9999, again=double),
        "all at once, hang up after 10 s":  dict(first=0, patience=10, again=lambda tries: 0),
        "the same, but random pauses":      dict(first=0, patience=10, again=double),
        "the same, and a door for 50,000":  dict(first=0, patience=10, again=double, door=50_000),
        "random in 30 s from the start":    dict(first=30, patience=10, again=double)}
if __name__ == "__main__":
    print(f"{'phones that are back':34}{'10 s':>7}{'34 s':>7}{'60 s':>7}{'120 s':>7}{'300 s':>7}{'all back':>10}  longest line  wasted logins")
    for name, how in RUNS.items():
        curve, longest, wasted = storm(**how)
        print(f"{name:34}" + "".join(f"{curve[s * TICKS - 1] / PHONES:7.0%}" for s in (10, 34, 60, 120, 300))
              + f"{next((f'{t / TICKS:.0f} s' for t, b in enumerate(curve, 1) if b == PHONES), 'never'):>10}{longest:14,}{wasted:15,}")
        if "10 s" in name: assert curve[-1] == 10 * 10_000                            # by hand: 10 s x 10,000/s, then never again
