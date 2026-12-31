# Step 3: a long list of prices. A change makes a new list and shares nearly all of the old one.
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class SharedList:
    root: tuple = ()                    # tuples of tuples, the values lie at the bottom
    size: int = 0
    depth: int = 1                      # how many tuples lie on the way to a value
    width: int = 32                     # places in one tuple

    def __post_init__(self):
        if type(self.width) is not int or self.width < 2:
            raise ValueError("a node needs two places or more")

    @classmethod
    def of(cls, values, width=32):      # builds all levels from the bottom up
        cls(width=width)                # refuses a bad width
        nodes, depth = list(values), 0
        size = len(nodes)
        while depth == 0 or len(nodes) > 1:
            nodes = [tuple(nodes[k:k + width]) for k in range(0, len(nodes), width)]
            depth += 1
        return cls(nodes[0] if nodes else (), size, depth, width)

    def __len__(self):
        return self.size

    def _check(self, i):
        if type(i) is not int or not 0 <= i < self.size:
            raise IndexError(f"no item {i!r} in a list of {self.size}")

    def __getitem__(self, i):
        self._check(i)
        node = self.root
        for level in range(self.depth - 1, -1, -1):
            node = node[i // self.width ** level % self.width]
        return node

    def replaced(self, i, value):
        self._check(i)
        return replace(self, root=self._copy(self.root, self.depth - 1, i, value))

    def appended(self, value):
        root, depth = self.root, self.depth
        if self.size == self.width ** depth:        # full: one more level on top
            root, depth = (root,), depth + 1
        return replace(self, root=self._copy(root, depth - 1, self.size, value), size=self.size + 1, depth=depth)

    def _copy(self, node, level, i, value):         # copies one node on each level
        place = i // self.width ** level % self.width
        if level:
            below = node[place] if place < len(node) else ()
            value = self._copy(below, level - 1, i, value)
        return node[:place] + (value,) + node[place + 1:]

def nodes(shared):                      # the ids of all its tuples
    found, level = set(), [shared.root]
    for depth in range(shared.depth, 0, -1):
        found.update(map(id, level))
        level = [child for node in level for child in node] if depth > 1 else []
    return found

if __name__ == "__main__":
    number3 = SharedList.of([1999] * 1000)
    number4 = number3.replaced(417, 1799)
    before, after = nodes(number3), nodes(number4)
    print("item 417 in number 3:", number3[417], "| in number 4:", number4[417])
    print(f"number 3 has {len(before)} nodes on {number3.depth} levels")
    print(f"number 4 has {len(after - before)} new ones and shares {len(after & before)}")
    million = SharedList.of([1999] * 1_000_000)
    changed = million.replaced(417_043, 1799)
    print(f"a million: {len(nodes(million)):,} nodes, {len(nodes(changed) - nodes(million))} new ones for a change")
