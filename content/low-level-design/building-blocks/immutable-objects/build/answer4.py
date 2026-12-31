# Exercise 4: many changes at once. Each node on the way is copied once, not once per change.
import random
from dataclasses import replace
from step3 import SharedList, nodes

def replaced_many(shared, changes):
    for i in changes:
        shared._check(i)

    def copy(node, level, items):
        new, groups = list(node), {}                # a node in pencil, that nobody else can see
        for i in items:
            groups.setdefault(i // shared.width ** level % shared.width, []).append(i)
        for place, inside in groups.items():
            new[place] = copy(node[place], level - 1, inside) if level else changes[inside[-1]]
        return tuple(new)                           # and now in ink
    return replace(shared, root=copy(shared.root, shared.depth - 1, list(changes))) if changes else shared

shared = SharedList.of([1999] * 1_000_000)
for count in (1, 1_000, 100_000):
    changes = {i: 1799 for i in random.Random(5).sample(range(1_000_000), count)}
    new = replaced_many(shared, changes)
    assert all(new[i] == 1799 for i in changes) and sum(value == 1799 for value in new) == count
    print(f"{count:7,} changes: {len(nodes(new) - nodes(shared)):6,} new nodes, one by one {count * shared.depth:7,} copies")
