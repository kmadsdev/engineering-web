# Exercise 4: equal values keep their order, with a sort that doesn't care. python3 ex4.py
import random
from step4 import introsort

children = [("Ana", 1), ("Ben", 0), ("Cleo", 1), ("Dan", 0), ("Eva", 1), ("Finn", 0), ("Gus", 2)] * 6
random.seed(36)


class ByMedals:
    def __init__(self, child, place):
        self.child, self.place = child, place

    def __lt__(self, other):
        return self.child[1] < other.child[1]


class ByMedalsAndPlace(ByMedals):
    def __lt__(self, other):
        return (self.child[1], self.place) < (other.child[1], other.place)


right = sorted(range(len(children)), key=lambda i: children[i][1])
for kind in (ByMedals, ByMedalsAndPlace):
    a = [kind(c, i) for i, c in enumerate(children)]
    introsort(a)
    places = [x.place for x in a]
    print(f"{kind.__name__:17} first places: {places[:8]}  equal ones in order: {places == right}")
