# How many rows an entry climbs or sinks. Counted, not timed. Run: python3 climb.py
import random, sys
sys.path.insert(0, "build")
from step1 import push, sink
from step3 import build

def above(i):
    rows = 0
    while i:
        i, rows = (i - 1) // 2, rows + 1
    return rows

def climb(heap, x):
    """Rows that x would climb if it were pushed now. The heap stays as it is."""
    i, rows = len(heap), 0
    while i and x < heap[(i - 1) // 2]:
        i, rows = (i - 1) // 2, rows + 1
    return rows

def below(i, n):
    """How many entries lie at place i and under it."""
    first, last, total = i, i, 0
    while first < n:
        total += min(last, n - 1) - first + 1
        first, last = 2 * first + 1, 2 * last + 2
    return total

def by_formula(n):
    """Mean climb into a heap that was built in one go from n mixed values."""
    path, i = [], n
    while i:
        i = (i - 1) // 2
        path.append(below(i, n))
    chance = total = 0.0
    for size in reversed(path):                            # from the top down to the parent
        chance += (1 - chance) / (size + 1)
        total += chance
    return total

if __name__ == "__main__":
    rng = random.Random(22)
    assert abs(by_formula(7) - (0.125 + 0.34375 + 0.671875)) < 1e-12
    print("one more entry for a heap that was built in one go")
    print("entries    rows above   climbs on average   by formula")
    for n in (7, 1023, 1500, 65535):
        tries, made = (400 if n < 10_000 else 8), 0
        for _ in range(tries):
            heap = [rng.random() for _ in range(n)]
            build(heap)
            made += sum(climb(heap, rng.random()) for _ in range(1000)) / 1000
        assert abs(made / tries - by_formula(n)) < 0.12
        print(f"{n:7,} {above(n):12} {made / tries:19.2f} {by_formula(n):12.2f}")
    n, heap, rows = 131_071, [], [0] * 18
    for _ in range(n):
        x = rng.random()
        rows[climb(heap, x)] += 1
        push(heap, x)
    mean = sum(k * r for k, r in enumerate(rows)) / n
    print(f"\n131,071 pushes into a heap that grows from nothing: {mean:.2f} rows on average")
    for k in range(8):
        print(f"climbs {k} rows  {100 * rows[k] / n:5.1f} %")
    print("1,000 more that are later than all others climb", sum(climb(heap, 1 + i) for i in range(1000)), "rows")
    sunk = 0
    for _ in range(3000):                                  # pop, and see how deep the last one sinks
        last = heap.pop()
        heap[0] = last
        sink(heap, 0)
        sunk += above(len(heap) - 1) - above(heap.index(last))
    print(f"after a pop, the entry from the end lands {sunk / 3000:.2f} rows above the lowest row on average")
