# Exercise 2: take the first out and put a new one in, with one sink. Run: python3 answer2.py
import random
from step1 import pop, push, sink

def replace(heap, item):
    first = heap[0]                                        # an empty heap: IndexError
    heap[0] = item
    sink(heap, 0)
    return first

rng = random.Random(1)
one, two = [], []
for x in (rng.randrange(100) for _ in range(500)):
    push(one, x)
    push(two, x)
for _ in range(20_000):
    x = rng.randrange(100)
    answer = pop(two)
    push(two, x)
    assert replace(one, x) == answer
print("20,000 times the same answer as pop and push. Left the same:", sorted(one) == sorted(two))
