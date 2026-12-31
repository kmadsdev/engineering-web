# Exercise 2: how many names lie in a range, without visiting them. python3 ex2.py
import random
from step5 import plant, rank

def how_many(root, first, last):                          # first <= name < last
    return max(0, rank(root, last) - rank(root, first))

root, names = None, random.Random(20).sample(range(1_000_000), 20_000)
for name in names: root = plant(root, name)
for first, last in (250_000, 750_000), (0, 1_000_000), (min(names), max(names)), (7, 3):
    assert how_many(root, first, last) == sum(first <= name < last for name in names)
    print(first, "to", last, "->", how_many(root, first, last))
