# Exercise 4: groups that aren't majorities. With 5 acceptors, which pairs of sizes are safe, and who may be down?
from itertools import combinations

print("first calls  second calls  always meet  down: values go on  down: a new caller can start")
for ask, tell in [(3, 3), (4, 2), (5, 1), (3, 2), (2, 4)]:
    meet = all(set(a) & set(t) for a in combinations(range(5), ask) for t in combinations(range(5), tell))
    print(f"{ask:11}  {tell:12}  {'yes' if meet else 'NO':11}  {5 - tell:19}  {5 - ask:29}")
    assert meet == (ask + tell > 5)
