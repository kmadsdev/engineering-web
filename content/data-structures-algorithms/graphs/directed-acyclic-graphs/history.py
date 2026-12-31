"""Is one commit an ancestor of another? Counts the visits with and without levels. Run: python3 history.py"""
import heapq
import random

def make(n=100_000, seed=28):
    """Commit i has a recent parent, one in five has two."""
    rng, parents, level = random.Random(seed), [()], [1]
    for i in range(1, n):
        choice = {rng.randrange(max(0, i - 40), i) for _ in range(2 if rng.random() < 0.2 else 1)}
        parents.append(tuple(choice))
        level.append(1 + max(level[p] for p in choice))
    return parents, level

def is_ancestor(old, new, parents, level=None):
    """Walks from new to its parents. With levels it never goes below the level of old."""
    seen, todo = {new}, [new]
    while todo:
        here = todo.pop()
        if here == old:
            return True, len(seen)
        for p in parents[here]:
            if p not in seen and (level is None or level[p] > level[old] or p == old):
                seen.add(p)
                todo.append(p)
    return False, len(seen)

parents, level = make()
rng, plain, short, yes = random.Random(4), [], [], 0
for _ in range(1000):
    new = rng.randrange(50_000, 100_000)
    old = new - rng.randrange(1, 1000)
    a, b = is_ancestor(old, new, parents), is_ancestor(old, new, parents, level)
    assert a[0] == b[0]
    yes += a[0]
    if not a[0]:
        plain.append(a[1])
        short.append(b[1])
print(f"100,000 commits, 1,000 questions: {yes} times yes, {len(plain)} times no")
print(f"commits visited for a no, on average: {sum(plain) / len(plain):,.0f} without levels, {sum(short) / len(short):,.0f} with levels")
