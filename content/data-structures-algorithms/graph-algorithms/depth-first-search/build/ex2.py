# Exercise 2: the kind of every import, from the times alone. python3 ex2.py
from step2 import SHOP
from step3 import walk_rope

def kind(u, v, came, left, parent):
    if parent.get(v) == u:
        return "tree"
    if came[v] <= came[u] and left[u] <= left[v]:
        return "back"
    if came[u] < came[v] and left[v] < left[u]:
        return "forward"
    return "cross"

came, left = walk_rope(SHOP)
parent = {}
for v in SHOP:                          # the parent is the last one that was open when v came
    open_then = [u for u in SHOP if came[u] < came[v] < left[u]]
    if open_then:
        parent[v] = max(open_then, key=came.get)
for u in SHOP:
    for v in SHOP[u]:
        print(f"{u:9} -> {v:9} {kind(u, v, came, left, parent)}")
