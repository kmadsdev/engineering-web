# C dies and T1 sits on one row of shard 3. Who else has to wait? A pool of 100 connections, 2,000 ordinary
# requests a second of 2 ms each, and one row that is wanted 40 times a second.
# Run: python3 crash.py
import heapq, random

POOL, ORDINARY, WORK, HOT, GIVE_UP = 100, 2000, 0.002, 40, 5.0

def run(back, lock_timeout=None, seed=1, end=60.0, start=5.0):
    """Requests answered in each second. C is away from `start` to `start + back`, and the hot row with it."""
    rng, events, t = random.Random(seed), [], 0.0
    while t < end:                                 # arrivals, at random moments
        t += rng.expovariate(ORDINARY + HOT)
        events.append((t, rng.random() < HOT / (ORDINARY + HOT)))
    good, free, waiting = [0] * int(end), [0.0] * POOL, []   # free: when each connection is free again
    heapq.heapify(free)
    full = None
    for at, hot in events:
        begin = max(at, free[0])                   # wait for a connection, in the order of arrival
        if begin - at > GIVE_UP:
            continue                               # the caller has given up long ago
        locked = hot and start <= begin < start + back
        if begin > at and full is None:
            full = at - start
        done = begin + WORK
        ok = True
        if locked:
            done = start + back + WORK
            if lock_timeout is not None and begin + lock_timeout < done:
                done, ok = begin + lock_timeout, False
        heapq.heapreplace(free, done)
        if ok and done - at <= GIVE_UP and done < end:
            good[int(done)] += 1
    return good, full

if __name__ == "__main__":
    fills = (POOL - ORDINARY * WORK) / HOT
    print(f"by hand: {ORDINARY * WORK:.0f} connections do the ordinary work, {HOT} more a second wait for the row, full after {fills:.1f} s")
    rows = {"C away 30 s": run(30), "C away 0.3 s": run(0.3), "30 s, lock_timeout 1 s": run(30, 1.0)}
    print(f"{'answered per second':24} second 5     6     7     8    20    34    35    36   whole minute")
    for name, (good, full) in rows.items():
        want = sum(run(0)[0])
        print(f"{name:24} " + " ".join(f"{good[s]:5}" for s in (4, 5, 6, 7, 19, 33, 34, 35)) + f"   {sum(good) / want:7.1%}" + (f", pool full after {full:.1f} s" if full else ""))
    held = ORDINARY * WORK + HOT * 1.0
    print(f"with the limit {held:.0f} of {POOL} connections are busy, and only requests for this one row fail: {HOT / (ORDINARY + HOT):.1%}")
    assert held < POOL and abs(rows['C away 30 s'][1] - fills) < 0.6
