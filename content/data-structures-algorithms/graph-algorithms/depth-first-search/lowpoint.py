# Three sockets A <-> B <-> C, and the kernel's test for "one group" from Linux 6.10. python3 lowpoint.py
def groups(graph, start, unify):
    index, low, open_, result = {}, {}, [], []
    def visit(u):
        index[u] = low[u] = len(index) + 1
        open_.append(u)
        for v in graph[u]:
            if v not in index:
                visit(v)
                low[u] = min(low[u], low[v])
            elif v in open_:
                low[u] = min(low[u], low[v])        # the kernel takes low here, Tarjan's paper the index
        if low[u] == index[u]:                      # u is the first of its group
            group = open_[open_.index(u):]
            del open_[open_.index(u):]
            if unify:                               # the repair of September 2026
                for v in group:
                    low[v] = low[u]
            result.append(group)
    visit(start)
    return result, low

for title, row in [("B looks at C first", ["C", "A"]), ("B looks at A first", ["A", "C"])]:
    for unify in (False, True):
        result, low = groups({"A": ["B"], "B": row, "C": ["B"]}, "A", unify)
        assert result == [["A", "B", "C"]]          # the group itself is right every time
        print(f"{title}, {'repaired:' if unify else 'as in 6.10:':11} numbers {low}, test sees",
              "one group" if len(set(low.values())) == 1 else "somebody outside")
