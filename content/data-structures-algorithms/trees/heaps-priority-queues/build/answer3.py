# Exercise 3: all entries up to x, without popping. Run: python3 answer3.py
import random
from step3 import build

def up_to(heap, x):
    found, looked, todo = [], 0, [0]
    while todo:
        i = todo.pop()
        if i < len(heap):
            looked += 1
            if heap[i] <= x:                               # if not, nothing below it can be
                found.append(heap[i])
                todo += [2 * i + 1, 2 * i + 2]
    return found, looked

heap = random.Random(3).sample(range(1_000_000), 100_000)
build(heap)
found, looked = up_to(heap, 500)
assert sorted(found) == sorted(x for x in heap if x <= 500)
assert looked <= 2 * len(found) + 1
print(f"{len(found)} entries found, {looked} of 100,000 looked at")
