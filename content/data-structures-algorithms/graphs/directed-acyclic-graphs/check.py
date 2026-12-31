"""Holds the programs of build/ against plain programs that try everything. Run: python3 check.py"""
import random
import sys
from itertools import permutations, product
sys.path.insert(0, "build")
from step1 import order
from step2 import circle
from step3 import behind, longest, order as counted
from step4 import cook, rest
from onepass import ways

def has_order(steps, arrows):
    """Tries every order of the steps. Good is one in which each arrow points forward."""
    return any(all(row.index(u) < row.index(v) for u, v in arrows) for row in permutations(steps))

def all_paths(start, arrows):
    """Lists every path that begins at start, one by one. Ends only without circles."""
    yield [start]
    for u, v in arrows:
        if u == start:
            for path in all_paths(v, arrows):
                yield [start] + path

def compare(steps, arrows, minutes):
    paths = [p for s in steps for p in all_paths(s, arrows)]
    slow = max(sum(minutes[s] for s in p) for p in paths)
    fast, chain = longest(minutes, arrows)
    assert max(rest(minutes, arrows).values()) == slow == cook(minutes, arrows, len(steps))[0]
    assert fast == slow == sum(minutes[s] for s in chain) and chain in paths
    for s in steps:
        assert set(behind(s, arrows)) == {p[-1] for p in paths if p[0] == s and len(p) > 1}
        for t in steps:
            assert ways(steps, arrows, s, t) == sum(p[0] == s and p[-1] == t for p in paths)

def refuses(program, *words):
    try:
        program(*words)
    except ValueError as error:
        return "circle" in str(error)

assert longest({}, []) == (0, []) and cook({}, [], 2) == (0, []) and order([], []) == [] and circle([], []) is None
for loop in ([(1, 1)], [(0, 1), (1, 0)], [(0, 1), (1, 2), (2, 1)]):
    minutes = {0: 1, 1: 1, 2: 1}
    assert refuses(longest, minutes, loop) and refuses(cook, minutes, loop, 2) and refuses(cook, minutes, loop, 2, True)

rng, acyclic, graphs = random.Random(28), [], 0
for n in range(1, 5):
    steps, count = list(range(n)), 0
    pairs = [(u, v) for u in steps for v in steps]            # with arrows from a step to itself
    for bits in product((0, 1), repeat=len(pairs)):
        arrows = [p for p, bit in zip(pairs, bits) if bit]
        no_circle = not any(s in behind(s, arrows) for s in steps)
        found = circle(steps, arrows)
        assert has_order(steps, arrows) == no_circle == (found is None) == (len(order(steps, arrows)) == n) == (len(counted(steps, arrows)) == n)
        if found:
            assert found[0] == found[-1] and all(a in arrows for a in zip(found, found[1:]))
        for row in ([counted(steps, arrows)] if no_circle else []):
            assert all(row.index(u) < row.index(v) for u, v in arrows)
        graphs, count = graphs + 1, count + no_circle
        if no_circle:
            compare(steps, arrows, {s: rng.randint(1, 9) for s in steps})
    acyclic.append(count)
assert acyclic == [1, 3, 25, 543]                             # typed by hand from the known table
print(f"{graphs:,} graphs with 1 to 4 steps: 'has an order' and 'has no circle' always agree")
print("without a circle:", " + ".join(map(str, acyclic)), "=", sum(acyclic))
for _ in range(2000):
    steps = list(range(rng.randint(5, 8)))
    hidden = rng.sample(steps, len(steps))                    # arrows only forward in a hidden order
    arrows = [(u, v) for i, u in enumerate(hidden) for v in hidden[i + 1:] if rng.random() < 0.4]
    rng.shuffle(arrows)
    compare(steps, arrows, {s: rng.randint(1, 9) for s in steps})
print("2,000 random graphs with 5 to 8 steps: longest chain, number of paths and reach agree with a list of all paths")
