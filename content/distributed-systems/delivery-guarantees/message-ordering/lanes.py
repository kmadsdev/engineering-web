# Real threads: events per second and wrong orders for five ways to share the work. Run: python3 lanes.py
# 600 orders, each with "paid" and "canceled". The work is a pause of 2 ms on average (exponential).
import random, threading, time
from collections import deque

ORDERS, MEAN = 600, 0.002

def log(apart):
    out = []
    for start in range(0, ORDERS, apart):
        block = range(start, min(start + apart, ORDERS))
        out += [(o, 1) for o in block] + [(o, 2) for o in block]
    return out

def run(way, workers, apart, seed):
    rng = random.Random(seed)
    events = deque((o, v, rng.expovariate(1 / MEAN)) for o, v in log(apart))
    total, status, cond, busy, lanes, ready = len(events), {}, threading.Condition(), set(), {}, deque()
    if way == "lanes":                                 # a lane per order, a worker takes any lane that's free
        for o, v, pause in events:
            lanes.setdefault(o, deque()).append((o, v, pause))
        ready.extend(lanes)
    left = [total]

    def take():
        if way == "lanes":
            return lanes[ready.popleft()].popleft() if ready else None
        if way == "door" and events and events[0][0] in busy:
            return None                                # the next event's order is in work: everybody waits
        return events.popleft() if events else None

    def work():
        while True:
            with cond:
                while (event := take()) is None:
                    if not left[0]:
                        return
                    cond.wait()
                left[0] -= 1
                order, version, pause = event
                busy.add(order)
            time.sleep(pause)
            with cond:
                if way != "versions" or version > status.get(order, 0):
                    status[order] = version            # in work order: the last one who writes wins
                busy.discard(order)
                if way == "lanes" and lanes[order]:
                    ready.append(order)
                cond.notify_all()

    threads = [threading.Thread(target=work) for _ in range(workers)]
    start = time.perf_counter()
    for t in threads: t.start()
    for t in threads: t.join()
    return total / (time.perf_counter() - start), sum(v != 2 for v in status.values())

if __name__ == "__main__":
    print("way       threads  apart   events/s (3 runs)   wrong of 600 (3 runs)")
    for way, workers, apart in [("pool", 1, 1), ("pool", 4, 1), ("pool", 16, 1), ("lanes", 4, 1), ("lanes", 16, 1),
                                ("versions", 4, 1), ("versions", 16, 1), ("door", 16, 1), ("door", 16, 50)]:
        runs = [run(way, workers, apart, seed) for seed in (1, 2, 3)]
        rates, wrong = sorted(r for r, _ in runs), sorted(w for _, w in runs)
        print(f"{way:<9} {workers:>7} {apart:>6}   {rates[0]:>6,.0f} to {rates[2]:>6,.0f}   {wrong[0]:>8} to {wrong[2]}")
        assert way == "pool" or not wrong[2]
