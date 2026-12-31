# Exercise 1: the ten tallest of 400, and in order. python3 ex1.py
import random
from step3 import Counted, quicksort3
from step5 import select


def largest(a, count):
    """The largest ones, tallest first. The order inside a changes."""
    count = min(max(count, 0), len(a))
    if count == 0:
        return []
    select(a, len(a) - count)             # now they stand at the end, in any order
    end = a[len(a) - count:]
    quicksort3(end)
    return end[::-1]


random.seed(36)
line = [Counted(v) for v in random.sample(range(1, 401), 400)]
Counted.looks = 0
print([c.value for c in largest(line, 10)], Counted.looks, "comparisons")
print(largest([3, 1, 2], 0), largest([3, 1, 2], 5), largest([], 2))
