# Step 2: the same table as a tree of bits. At most one step per bit, however many routes there are.
# Run: python3 step2.py, or python3 step2.py 10.20.7.130
import random
import sys

from step1 import ROUTER_A, addresses, longest, parse


def build(routes):
    root = [None, None, None]                                      # the child for 0, the child for 1, a route
    for net, length, route in routes:
        node = root
        for depth in range(length):
            bit = net >> (31 - depth) & 1
            if node[bit] is None:
                node[bit] = [None, None, None]
            node = node[bit]
        node[2] = route
    return root


def lookup(root, address, seen=lambda depth, route: None):
    node, best = root, root[2]
    if best:
        seen(0, best)
    for depth in range(32):
        node = node[address >> (31 - depth) & 1]
        if node is None:
            seen(depth, None)                                      # the path ends: nothing longer can fit
            break
        if node[2]:
            best = node[2]                                         # remember it and go on
            seen(depth + 1, best)
    return best


def count(node):
    return 1 + sum(count(child) for child in node[:2] if child)


if __name__ == "__main__":
    routes = parse(ROUTER_A)
    root = build(routes)
    for a in addresses(sys.argv[1:] or ["10.20.7.200"]):
        bits = f"{int(a):032b}"
        print(a, "=", " ".join(bits[i:i + 8] for i in range(0, 32, 8)))

        def seen(depth, route):
            what = f"remember {route['prefix']}, next {route.get('via', 'the receiver')}" if route else "no child for the next bit: stop"
            print(f"  after {depth:2} bits  {what}")

        print("  answer:", lookup(root, int(a), seen)["prefix"])
    for a in [random.getrandbits(32) for _ in range(20000)] + [r[0] + d for r in routes for d in (0, 1)]:
        assert lookup(root, a) == longest(routes, a)
    print(f"{len(routes)} routes, {count(root)} nodes, same answers as the list for 20,000 random addresses")
