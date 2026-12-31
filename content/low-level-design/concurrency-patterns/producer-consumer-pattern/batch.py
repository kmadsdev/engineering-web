# What does it cost to hand an item over, alone or in bundles of 10 and 100? Run: python3 batch.py
# Python's own queue.Queue with room for 1,000 items, one thread puts, one takes. The rows take turns.
import queue, sys, time
from threading import Thread

ITEMS, ROOM, ROUNDS = 50_000, 1_000, 40

def two_threads(bundle):
    line = queue.Queue(ROOM // bundle)
    def fill():
        for start in range(0, ITEMS, bundle):
            line.put(list(range(start, start + bundle)))
    total, left = 0, ITEMS
    producer = Thread(target=fill)
    begin = time.perf_counter()
    producer.start()
    while left:
        items = line.get()
        for item in items:
            total += item
        left -= len(items)
    spent = time.perf_counter() - begin
    producer.join()
    assert total == ITEMS * (ITEMS - 1) // 2
    return spent

def one_thread(bundle):
    """The control: the same calls, but nobody ever has to sleep or be woken."""
    line, total = queue.Queue(ROOM // bundle), 0
    begin = time.perf_counter()
    for start in range(0, ITEMS, ROOM):
        for at in range(start, start + ROOM, bundle):
            line.put(list(range(at, at + bundle)))
        for _ in range(ROOM // bundle):
            for item in line.get():
                total += item
    spent = time.perf_counter() - begin
    assert total == ITEMS * (ITEMS - 1) // 2
    return spent

best = {}
for _ in range(ROUNDS):
    for name, test in (("two threads", two_threads), ("one thread", one_thread)):
        for bundle in (1, 10, 100):
            spent = test(bundle)
            best[name, bundle] = min(spent, best.get((name, bundle), spent))
print(f"Python {sys.version.split()[0]}, {ITEMS:,} items, room for {ROOM:,}, best of {ROUNDS} rounds")
print("              items at a time   ns per item   items per second")
for (name, bundle), spent in best.items():
    each = spent / ITEMS * 1e9
    print(f"{name:12}  {bundle:15}   {each:11.0f}   {1000 / each:9.1f} million")
