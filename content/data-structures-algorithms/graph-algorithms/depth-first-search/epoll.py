# The depth check of Linux's epoll before and after July 2025, on one graph in two orders. python3 epoll.py
MAX = 4                                             # EP_MAX_NESTS

def before(graph, to):                              # as in Linux 6.14
    seen = set()
    def visit(u, depth):
        seen.add(u)
        for v in graph.get(u, []):
            if v in seen:
                continue                            # finished: skip it, and forget how deep it was
            if depth > MAX or visit(v, depth + 1) == "refused":
                return "refused"
        return "allowed"
    return visit(to, 0)

def after(graph, to):                               # as in Linux 6.17, with nothing above the new link
    below = {}
    def visit(u, depth):
        if u in below:
            return below[u]                         # finished: its number still counts
        below[u] = result = 0
        for v in graph.get(u, []):
            result = max(result, 99 if depth > MAX else visit(v, depth + 1) + 1)
            if result > MAX:
                break
        below[u] = result
        return result
    return "refused" if visit(to, 0) + 1 > MAX else "allowed"     # + 1: the new link itself

def longest(graph, u):
    return max((1 + longest(graph, v) for v in graph.get(u, [])), default=0)

chain = lambda k: {i: [i + 1] for i in range(k)}
assert [before(chain(k), 0) for k in (3, 4, 5, 6)] == ["allowed", "allowed", "allowed", "refused"]
assert [after(chain(k), 0) for k in (3, 4, 5, 6)] == ["allowed", "refused", "refused", "refused"]
rest = {"y": ["z"], "z": ["x"], "x": ["a"], "a": ["b"], "b": ["c"]}
for row in (["x", "y"], ["y", "x"]):
    graph = {"w": row, **rest}
    assert longest(graph, "w") == 6
    print(f"w looks at {' then '.join(row)}: longest chain below it {longest(graph, 'w')}, before: {before(graph, 'w')}, after: {after(graph, 'w')}")
