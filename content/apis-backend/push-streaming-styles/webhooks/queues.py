"""9,000 shops and 100 connections. At minute 5 the biggest shop stops answering, at minute 35 it's back.
How old is the news when the healthy shops get it? Run: python3 queues.py"""
import heapq, random
from collections import deque
POOL, CAP, NORMAL, LIMIT, RATE, BIG = 100, 10, 0.2, 10.0, 10e6 / 86400, 0.10
DOWN, UP, END = 300, 2100, 3900
PAUSES = [5, 300, 1800, 7200]

def run(cap=None, big=BIG, fail=LIMIT, retries=True, seed=6):
    """Returns {minute: median age in seconds of the healthy news that was due in that minute}."""
    rng = random.Random(seed)
    t, order, future = 0.0, 0, []                            # future: (time, order, kind, due since, big?, attempt)
    line, aside, free, busy = deque(), deque(), POOL, 0      # aside: slips of the big shop beyond its share
    ages = {}
    def push(when, kind, due, is_big, attempt):
        nonlocal order; order += 1; heapq.heappush(future, (when, order, kind, due, is_big, attempt))
    push(0, "new", 0, False, 0)
    while future:
        t, _, kind, due, is_big, attempt = heapq.heappop(future)
        if kind == "new":
            if t < END: push(t + rng.expovariate(RATE), "new", 0, False, 0)
            line.append((t, rng.random() < big, 1))
        elif kind == "due": line.append((t, is_big, attempt))
        else:                                                # a call has ended
            free += 1; busy -= is_big
            if kind == "failed" and retries and attempt <= len(PAUSES): push(t + PAUSES[attempt - 1], "due", 0, is_big, attempt + 1)
        while free:
            if aside and busy < cap: due, is_big, attempt = aside.popleft()
            elif line:
                due, is_big, attempt = line.popleft()
                if cap and is_big and busy >= cap: aside.append((due, is_big, attempt)); continue
            else: break
            free -= 1; busy += is_big
            bad = is_big and DOWN <= t < UP
            push(t + (fail if bad else NORMAL), "failed" if bad else "done", due, is_big, attempt)
            if not is_big and due < END: ages.setdefault(int(due // 60), []).append(t - due)
    return {m: sorted(a)[len(a) // 2] for m, a in ages.items()}

MINUTES = (4, 6, 10, 20, 34, 40, 50, 60)
VARIANTS = [("one line for all", {}), ("at most 10 per shop", {"cap": CAP}), ("one line, door closed", {"fail": 0.08}), ("one line, average shop", {"big": 1 / 9000})]
def table(): return {name: run(**how) for name, how in VARIANTS}

if __name__ == "__main__":
    offered = RATE * (1 - BIG) * NORMAL + RATE * BIG * LIMIT
    print(f"by hand, without retries: {RATE * (1 - BIG) * NORMAL:.1f} + {RATE * BIG * LIMIT:.1f} = {offered:.1f} connections wanted, {POOL} there")
    hand = (offered - POOL) / POOL * (20.5 * 60 - DOWN)
    seen = run(retries=False)[20]
    print(f"by hand the news of minute 20 waits {hand:.0f} s, simulated {seen:.0f} s")
    assert abs(seen / hand - 1) < 0.1
    print("\nmedian wait in seconds of healthy news, by the minute in which it was due")
    print(f"{'minute':26}" + "".join(f"{m:7}" for m in MINUTES))
    for name, row in table().items(): print(f"{name:26}" + "".join(f"{row[m]:7.0f}" for m in MINUTES))
