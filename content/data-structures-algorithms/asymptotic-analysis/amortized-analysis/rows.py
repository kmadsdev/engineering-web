# rows.py: the dearest row of n operations, found exactly, for every structure of the page.
# Run: python3 rows.py arrays | others | graph
import math
import sys


def dearest(start, moves, n):
    """best[state] = the most that a row of k operations can cost if it ends in this state."""
    best, result = {start: 0}, [0]
    for _ in range(n):
        after = {}
        for state, cost in best.items():
            for new, price in moves(state):
                if after.get(new, -1) < cost + price:
                    after[new] = cost + price
        best = after
        result.append(max(best.values()))
    return result


def array(share, more=None):
    def moves(state):
        size, room = state
        if size < room:
            yield (size + 1, room), 1
        else:
            yield (size + 1, room + more if more else 2 * room), size + 1
        if size:
            size -= 1
            if share and room > 1 and size * share <= room:
                yield (size, room // 2), 1 + size
            else:
                yield (size, room), 1
    return moves


def counter(down):
    def moves(value):
        yield value + 1, bin(value ^ (value + 1)).count("1")
        if down and value:
            yield value - 1, bin(value ^ (value - 1)).count("1")
    return moves


def queue(state):                               # two stacks: values go in left, out right
    left, right = state
    yield (left + 1, right), 1
    if right:
        yield (left, right - 1), 1
    elif left:
        yield (0, left - 1), 2 * left + 1       # each value: out of one stack, into the other


def check(name, start, moves, potential, price, n):
    """Real cost + change of the potential <= price, in every state that n operations can reach."""
    seen, edge, most = {start}, [start], 0
    for _ in range(n):
        edge = [(s, new, cost) for s in edge for new, cost in moves(s)]
        for s, new, cost in edge:
            assert potential(new) >= 0
            most = max(most, cost + potential(new) - potential(s))
        edge = list({new for _, new, _ in edge} - seen)
        seen.update(edge)
    assert most <= price, (name, most)
    return most


# --- splay trees: a tree is (left, key, right) or None ---
def splay(tree, key):
    """The tree with `key` at its root, and the rotations that it took (Sleator and Tarjan, 1985)."""
    path = []
    while tree[1] != key:
        side = 0 if key < tree[1] else 2
        path.append((tree, side))
        tree = tree[side]
    a, _, b = tree
    turns = len(path)

    def hang(node, side, inner):                # the node, with `inner` where the path went on
        return (inner, node[1], node[2]) if side == 0 else (node[0], node[1], inner)
    while path:
        p, side = path.pop()
        if not path:                            # zig
            a, b = (a, hang(p, 0, b)) if side == 0 else (hang(p, 2, a), b)
            break
        g, outer = path.pop()
        if side == outer == 0:                  # zig-zig: the grandparent turns first
            b = hang(p, 0, b)
            b = (b[0], b[1], hang(g, 0, p[2]))
        elif side == outer:
            a = hang(p, 2, a)
            a = (hang(g, 2, p[0]), a[1], a[2])
        elif side == 2:                         # zig-zag
            a, b = hang(p, 2, a), hang(g, 0, b)
        else:
            a, b = hang(g, 2, a), hang(p, 0, b)
    return (a, key, b), turns


def nodes(tree):
    return 0 if tree is None else nodes(tree[0]) + 1 + nodes(tree[2])


def ranks(tree):                                # the potential: log2 of the size of every subtree
    return 0 if tree is None else ranks(tree[0]) + ranks(tree[2]) + math.log2(nodes(tree))


def shapes(low, high):
    if low > high:
        yield None
    for root in range(low, high + 1):
        for left in shapes(low, root - 1):
            for right in shapes(root + 1, high):
                yield (left, root, right)


def in_order(tree):
    return [] if tree is None else in_order(tree[0]) + [tree[1]] + in_order(tree[2])


ARRAYS = [("grow by 10 places", (0, 10), array(None, 10)), ("double, shrink at a half", (0, 1), array(2)),
          ("double, shrink at a quarter", (0, 1), array(4)), ("double, never shrink", (0, 1), array(None))]

if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else ""
    if what == "graph":
        for name, start, moves in ARRAYS[:3]:
            print(name, *["%.3f" % (c / max(k, 1)) for k, c in enumerate(dearest(start, moves, 256))], sep=",")
    elif what == "arrays":
        print("%-30s" % "stores per operation, n =" + "".join("%9d" % n for n in (10, 32, 128, 512)))
        for name, start, moves in ARRAYS:
            costs = dearest(start, moves, 512)
            print("%-30s" % name + "".join("%9.2f" % (costs[n] / n) for n in (10, 32, 128, 512)))
    elif what == "others":
        most = check("counter", 0, counter(False), lambda v: bin(v).count("1"), 2, 512)
        up, both = dearest(0, counter(False), 512), dearest(0, counter(True), 512)
        print("counter, only up:     potential step at most %d, 512 steps flip %d bits, %.2f each" % (most, up[512], up[512] / 512))
        print("counter, up and down: the dearest 512 steps flip %d bits, %.2f each" % (both[512], both[512] / 512))
        most = check("queue", (0, 0), queue, lambda s: 2 * s[0], 3, 64)
        q = dearest((0, 0), queue, 128)
        print("queue of two stacks:  potential step at most %d, the dearest 128 operations cost %d steps, %.2f each" % (most, q[128], q[128] / 128))
        tried = 0
        for n in range(1, 8):
            for tree in shapes(1, n):
                for key in range(1, n + 1):
                    sub = tree
                    while sub[1] != key:
                        sub = sub[0] if key < sub[1] else sub[2]
                    new, turns = splay(tree, key)
                    assert in_order(new) == list(range(1, n + 1)) and new[1] == key
                    bound = 3 * (math.log2(n) - math.log2(nodes(sub))) + 1
                    assert turns + ranks(new) - ranks(tree) <= bound + 1e-9
                    tried += 1
        print("splay tree:           %d searches in all trees of up to 7 keys, all within the bound" % tried)
        tree = None
        for key in range(1, 512):               # sorted arrival, never splayed: a chain
            tree = (tree, key, None)
        first = most = total = 0
        for key in range(1, 512):
            tree, turns = splay(tree, key)
            first = first or turns
            total += turns
        copies, credit = 1000 * (1024 + 1), 2 * 1024 - 1024 + 1
        print("1,000 appends, each to the same saved version of 1,024 values: %d stores, promised %d" % (copies, 3 * 1000 + credit))
        print("splay tree, chain of 511: the first search turns %d times, 511 searches %.2f each" % (first, total / 511))
    else:
        sys.exit("Say arrays, others or graph.")
