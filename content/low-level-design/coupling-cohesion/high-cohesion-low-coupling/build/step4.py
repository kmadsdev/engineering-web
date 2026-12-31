# Step 4: if one file changes, how many files can feel it? The share, over all files.
from itertools import product

def reach(needs):                                # needs[a] = the files that a uses
    names = sorted(set(needs) | {b for used in needs.values() for b in used})
    bit = {name: 1 << i for i, name in enumerate(names)}
    row = {a: bit[a] | sum(bit[b] for b in set(needs.get(a, ())) - {a}) for a in names}      # itself and its direct needs
    for via in names:                            # Warshall: may a path also pass through `via`?
        for a in names:
            if row[a] & bit[via]:
                row[a] |= row[via]
    return {a: [b for b in names if row[a] & bit[b]] for a in names}

def share(needs):
    got = reach(needs)
    return sum(map(len, got.values())) / len(got) ** 2 if got else 0.0

def plain(needs, start):                         # the check: walk along the arrows
    seen, todo = {start}, [start]
    while todo:
        for b in needs.get(todo.pop(), ()):
            if b not in seen:
                seen.add(b)
                todo.append(b)
    return sorted(seen)

if __name__ == "__main__":
    small = {"A": "BC", "B": "D", "C": "E", "E": "F"}
    for name, files in reach(small).items():
        print(name, "needs", len(files), "of 6:", " ".join(files))
    print(f"share: {share(small):.0%}")
    assert share(small) == 15 / 36               # by hand: 6 + 2 + 3 + 1 + 2 + 1 = 15
    tested = 0
    for n in range(5):                           # every graph with up to 4 files, also arrows from a file to itself
        cells = list(product(range(n), repeat=2))
        for arrows in product((0, 1), repeat=len(cells)):
            graph = {a: [b for (x, b), on in zip(cells, arrows) if on and x == a] for a in range(n)}
            assert reach(graph) == {a: plain(graph, a) for a in graph}
            tested += 1
    print(f"{tested:,} graphs: the same answer as the plain walk")
