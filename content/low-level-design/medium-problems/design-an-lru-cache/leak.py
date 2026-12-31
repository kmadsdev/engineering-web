# The fault that takes hours: whoever leaves the line stays on the board. Run: python3 leak.py
import bisect
import itertools
import os
import random
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from mistakes import StaysOnBoard
from step3 import LRUCache


def popular(keys, count, seed=118):
    """Reads of a few popular keys and many rare ones: key number r is asked for with weight 1/r."""
    dice = random.Random(seed)
    weights = list(itertools.accumulate(1 / rank for rank in range(1, keys + 1)))
    return [bisect.bisect_left(weights, dice.random() * weights[-1]) for _ in range(count)]


def run(make, reads, every):
    cache, hits, rows = make(1000), 0, []
    for number, key in enumerate(reads, 1):
        if cache.get(key) is None:
            cache.put(key, "1 KB")
        else:
            hits += 1
        if number % every == 0:
            steps, node = 0, cache.line.head.next
            while node is not cache.line.tail and steps < 5000:
                steps, node = steps + 1, node.next
            rows.append((number, hits / every * 100, len(cache.board), steps))
            hits = 0
    return rows


if __name__ == "__main__":
    reads = popular(20_000, 400_000)
    good, bad = run(LRUCache, reads, 50_000), run(StaysOnBoard, reads, 50_000)
    print("            right cache                    the one that forgets the board")
    print("  reads     hits %  on board  in line      hits %  on board  in line")
    for a, b in zip(good, bad):
        print(f"{a[0]:7,}     {a[1]:5.1f}  {a[2]:8,}  {a[3]:7,}       {b[1]:5.1f}  {b[2]:8,}  {b[3]:7,}")
