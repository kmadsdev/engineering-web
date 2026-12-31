# Exercise 5: a weaker promise. Everybody's own order counts, the clock on the wall doesn't.
from step1 import EARLY, STORY, one_sign
from itertools import permutations


def own_order(order):
    return all(later[0] != earlier[0] or later[1] >= earlier[2]
               for i, earlier in enumerate(order) for later in order[i + 1:])


def sequential(history):
    return any(own_order(order) and one_sign(order) for order in permutations(history))


TWICE = STORY + [("Carla", 13, 14, "read", "open")]
print("Carla sees closed, then Yann sees open: ", sequential(STORY))
print("Carla sees closed, then she sees open:  ", sequential(TWICE))
