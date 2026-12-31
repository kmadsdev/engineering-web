# Exercise 1: k of five acceptors have T1 under number 1. How many groups of three show it to the next caller?
from itertools import combinations

groups = list(combinations(range(5), 3))
for k in range(6):
    see = sum(any(i < k for i in g) for g in groups)
    print(f"{k} of 5 have it: {see:2} of {len(groups)} groups see it = {100 * see // len(groups)} %" + ("  <- chosen" if k == 3 else ""))
    assert k < 3 or see == len(groups)
