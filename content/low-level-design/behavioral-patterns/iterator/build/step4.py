# Step 4: a walk through a tree. Its place is a whole stack, written by hand or kept by a generator.
# Run: python3 step4.py
from functools import lru_cache


class TreeWalk:
    """Left side, the node itself, right side. A node is (left, name, right) or None."""

    def __init__(self, tree):
        self.waiting = []
        self._down(tree)

    def _down(self, node):
        while node:
            self.waiting.append(node)
            node = node[0]

    def __iter__(self):
        return self

    def __next__(self):
        if not self.waiting:
            raise StopIteration
        _, name, right = self.waiting.pop()
        self._down(right)
        return name


def tree_walk(node):
    if node:
        yield from tree_walk(node[0])
        yield node[1]
        yield from tree_walk(node[2])


@lru_cache(None)
def shapes(n, first=1):
    """Every tree with the names first, first + 1, ... in this order."""
    if n == 0:
        return [None]
    return [(left, first + k, right) for k in range(n)
            for left in shapes(k, first) for right in shapes(n - 1 - k, first + k + 1)]


if __name__ == "__main__":
    tree = (((None, "Ada", None), "Liv", (None, "Mirja", None)), "Valentin", (None, "Zeno", None))
    walk = TreeWalk(tree)
    print("start      waiting:", [node[1] for node in walk.waiting])
    for name in walk:
        print(f"{name:10} waiting:", [node[1] for node in walk.waiting])
    count = 0
    for n in range(8):
        for shape in shapes(n):
            count += 1
            assert list(TreeWalk(shape)) == list(tree_walk(shape)) == list(range(1, n + 1))
    print(count, "trees with 0 to 7 nodes: same order both ways")
