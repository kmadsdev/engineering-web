# Exercise 3: selection that no opponent can slow down. python3 ex3.py
import random
from itertools import product
from opponent import attack
from step3 import split3
from step4 import insertion
from step5 import select


def select5(a, k, lo=0, hi=None):
    """Median of medians: the pivot is the middle one of the middles of groups of five."""
    hi = len(a) - 1 if hi is None else hi
    while hi - lo >= 5:
        groups = 0
        for start in range(lo, hi - 3, 5):
            insertion(a, start, start + 4)
            a[lo + groups], a[start + 2] = a[start + 2], a[lo + groups]      # the middles go to the front
            groups += 1
        middle = lo + (groups - 1) // 2
        select5(a, middle, lo, lo + groups - 1)
        l, r = split3(a, lo, hi, a[middle])
        if l <= k <= r:
            return a[k]
        lo, hi = (lo, l - 1) if k < l else (r + 1, hi)
    insertion(a, lo, hi)
    return a[k]


for n in range(1, 8):
    for t in product(range(4), repeat=n):
        for k in range(n):
            assert select5(list(t), k) == sorted(t)[k]
random.seed(36)
print("questions for the middle one        n = 400        800      1,600      3,200")
for name, way in (("step 5, against the opponent", select), ("groups of five, the same", select5)):
    print(f"{name:32}" + "".join(f"{attack(lambda a: way(a, n // 2), n)[0]:11,}" for n in (400, 800, 1600, 3200)))


class Counted(int):
    looks = 0

    def __lt__(self, other):
        Counted.looks += 1
        return int(self) < int(other)


for name, way in (("step 5, mixed values", select), ("groups of five, mixed values", select5)):
    row = ""
    for n in (400, 800, 1600, 3200):
        total = 0
        for _ in range(20):
            a = [Counted(v) for v in random.sample(range(n), n)]
            Counted.looks = 0
            assert way(a, n // 2) == n // 2
            total += Counted.looks
        row += f"{total // 20:11,}"
    print(f"{name:32}" + row)
