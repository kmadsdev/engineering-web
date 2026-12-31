# Exercise 4: the chambers whose loss cuts somebody off. python3 ex4.py
from step1 import CAVE

def cut_points(graph):                      # double passages change nothing here
    came, low, found = {}, {}, set()
    def visit(u, parent):
        came[u] = low[u] = len(came) + 1
        children = 0
        for v in graph[u]:
            if v == parent:
                continue
            if v in came:
                low[u] = min(low[u], came[v])
            else:
                children += 1
                visit(v, u)
                low[u] = min(low[u], low[v])
                if parent is not None and low[v] >= came[u]:
                    found.add(u)
        if parent is None and children > 1: # the start has nobody above it
            found.add(u)
    for u in graph:
        if u not in came:
            visit(u, None)
    return found

def pieces(graph):
    seen, count = set(), 0
    for start in graph:
        if start not in seen:
            count += 1
            todo = [start]
            while todo:
                u = todo.pop()
                if u not in seen:
                    seen.add(u)
                    todo += graph[u]
    return count

def without(graph, gone):
    return {u: [v for v in row if v != gone] for u, row in graph.items() if u != gone}

found = cut_points(CAVE)
tried = {u for u in CAVE if pieces(without(CAVE, u)) > pieces(CAVE)}
print("with one walk:         ", *sorted(found))
print("by taking each one out:", *sorted(tried))
assert found == tried == {"Arch", "Echo"}
