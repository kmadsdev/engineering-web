"""Exercise 3: is there an edge u -> v? Halve the row instead of reading it."""
from bisect import bisect_left
from step1 import FLATS, KEYS
from step2 import strip
from step3 import reverse

def has(graph, u, v):                                      # needs sorted rows
    offsets, targets = graph
    at = bisect_left(targets, v, offsets[u], offsets[u + 1])
    return at < offsets[u + 1] and targets[at] == v

house = reverse(reverse(strip(FLATS, KEYS)))               # reversed twice: sorted rows
found = [(u, v) for u in range(FLATS) for v in range(FLATS) if has(house, u, v)]
print(len(found), "of", FLATS * FLATS, "questions say yes, the same as the pairs:", found == sorted(KEYS))
