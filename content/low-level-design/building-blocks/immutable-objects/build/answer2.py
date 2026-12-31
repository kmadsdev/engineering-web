# Exercise 2: take the last item away, and give the empty nodes and levels back.
from dataclasses import replace
from step3 import SharedList, nodes

def without_last(shared):
    if not shared.size:
        raise IndexError("nothing to take away")
    last, width = shared.size - 1, shared.width

    def cut(node, level):
        place = last // width ** level % width
        below = cut(node[place], level - 1) if level else ()
        return node[:place] + ((below,) if below else ())

    root, depth = cut(shared.root, shared.depth - 1), shared.depth
    while depth > 1 and len(root) < 2:              # a level with one child, or none, isn't needed
        root, depth = (root[0] if root else ()), depth - 1
    return replace(shared, root=root, size=last, depth=depth)

for width in (4, 32):
    shared = full = SharedList.of(range(1100), width)
    while shared.size:
        shorter = without_last(shared)
        assert shorter == SharedList.of(range(shorter.size), width)
        assert len(nodes(shorter) - nodes(shared)) <= shared.depth
        shared = shorter
    assert list(full) == list(range(1100))
print("1,100 times one less, and the full list is still full")
