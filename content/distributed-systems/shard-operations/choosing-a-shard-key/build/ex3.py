# Exercise 3: shop 1 is split on the day of its order 3,000. Nothing is moved. Run: python3 ex3.py
from collections import Counter
from step2 import SLOTS
from step4 import slot_of_order, slots_of
from step5 import shard_of_id

shards = {s: set() for s in range(16)}
numbers = []
for n in range(6000):
    parts = 1 if n < 3000 else 4
    number = n * SLOTS + slot_of_order(1, n, {1: parts})       # the number is written once and never changes
    numbers.append(number)
    shards[number % SLOTS % 16].add(number)
print("orders per shard:", dict(Counter(shard_of_id(x) for x in numbers)))
assert all(x in shards[shard_of_id(x)] for x in numbers)       # every old link still finds its order
newest = sorted((x for s in slots_of(1) for x in shards[s % 16]), reverse=True)[:20]
assert newest == sorted(numbers, reverse=True)[:20]            # and the list over four shards is complete
print("all 6,000 links and the list are right")
