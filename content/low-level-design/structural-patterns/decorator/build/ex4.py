"""Exercise 4: is any pair of neighbors in the stack free to change places?"""
from itertools import combinations

from step3 import ORDER
from step4 import survey


def difference(found, one, two):
    """How many pairs of orders differ only in these two neighbors, and which promises move."""
    looked, moved = 0, {}
    for order, kept in found.items():
        at = order.index(one)
        if order[at + 1:at + 2] == (two,):
            other = list(order)
            other[at], other[at + 1] = two, one
            looked += 1
            for name in kept:
                if kept[name] != found[tuple(other)][name]:
                    moved[name] = moved.get(name, 0) + 1
    return looked, moved


if __name__ == "__main__":
    found = survey(ORDER)
    for one, two in combinations(ORDER, 2):
        looked, moved = difference(found, one, two)
        print(f"{one:6} {two:6}", ", ".join(f"{name} in {n} of {looked}" for name, n in moved.items()) or "nothing moves")
