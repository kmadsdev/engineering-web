# Exercise 3: Quirin adds up his points. Is that a rule, and who wins?
from collections import Counter
from itertools import permutations
from step1 import ENTRIES
from step3 import check, wins

points = lambda p: p.color + p.shape + p.stem
print("points:", {p.name: points(p) for p in ENTRIES})
print("check:", check(wins(lambda a, b: points(a) > points(b)), ENTRIES))
for name, key in (("points", points), ("points, then color", lambda p: (points(p), p.color))):
    first = Counter(sorted(order, key=key, reverse=True)[0].name for order in permutations(ENTRIES))
    print(f"{name}: first prizes in 120 orders {dict(sorted(first.items()))}")
