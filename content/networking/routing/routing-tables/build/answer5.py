# Exercise 5: path compression. Run: python3 answer5.py
from step1 import ROUTER_A, parse
from step2 import build, count


def squeeze(node, top=False):
    """How many nodes stay, and how many of them lie on the longest way."""
    kids = [squeeze(child) for child in node[:2] if child]
    stays = top or node[2] is not None or len(kids) == 2
    return sum(k[0] for k in kids) + stays, max((k[1] for k in kids), default=0) + stays


root = build(parse(ROUTER_A))
nodes, deepest = squeeze(root, True)
print(f"{nodes} nodes are left of {count(root)}, at most {deepest} on one way")
