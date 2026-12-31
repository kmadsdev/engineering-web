# Exercise 3: the longest chain of imports below each module, right and wrong. python3 ex3.py
from step2 import find_cycle

SHOP = {"app": ["email", "format"], "email": ["format"], "format": ["words"], "words": [], "admin": ["format"]}

def deepest(graph, remember):
    assert find_cycle(graph) is None    # a circle would have no longest chain
    depth = {}
    def visit(u):
        depth[u] = 0                    # stands here until u is finished
        for v in graph[u]:
            if v not in depth:
                visit(v)
                depth[u] = max(depth[u], depth[v] + 1)
            elif remember:              # finished before: its number still counts
                depth[u] = max(depth[u], depth[v] + 1)
        return depth[u]
    for u in graph:
        if u not in depth:
            visit(u)
    return depth

print("finished ones skipped:", deepest(SHOP, False))
print("number remembered:    ", deepest(SHOP, True))
