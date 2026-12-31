"""Step 2: one strip and one small list, in two passes over the pairs."""
from array import array
from step1 import FLATS, KEYS

def strip(n, pairs):
    offsets = array("i", [0]) * (n + 1)
    for u, v in pairs:                                     # pass 1: count the keys of each flat
        if not (0 <= u < n and 0 <= v < n):
            raise ValueError(f"({u}, {v}): flats go from 0 to {n - 1}")
        offsets[u + 1] += 1
    for u in range(n):                                     # running total: where does each flat begin?
        offsets[u + 1] += offsets[u]
    targets = array("i", [0]) * len(pairs)
    free = offsets[:]                                      # the next free line of each flat
    for u, v in pairs:                                     # pass 2: put each key in its line
        targets[free[u]] = v
        free[u] += 1
    return offsets, targets

def row(graph, u):
    offsets, targets = graph
    return list(targets[offsets[u]:offsets[u + 1]])

if __name__ == "__main__":
    house = strip(FLATS, KEYS)
    print("offsets", *house[0])
    print("targets", *house[1])
    print("flat 3 has the keys of", row(house, 3))
    print("flat 5 has the keys of", row(house, 5))
