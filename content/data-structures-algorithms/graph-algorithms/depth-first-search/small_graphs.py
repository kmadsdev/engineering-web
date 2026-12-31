# Every small graph, against programs that try everything. python3 small_graphs.py
import sys
from itertools import permutations, product
from os.path import abspath, dirname, join
sys.path.insert(0, join(dirname(abspath(__file__)), "build"))
from step2 import find_cycle
from step3 import walk_rope, push_all
from step4 import bridges

def walk_calls(graph):                  # step 1, with every vertex as a start
    came, left, clock = {}, {}, iter(range(1, 2 * len(graph) + 1))
    def visit(u):
        came[u] = next(clock)
        for v in graph[u]:
            if v not in came:
                visit(v)
        left[u] = next(clock)
    for start in graph:
        if start not in came:
            visit(start)
    return came, left

def all_paths(graph, u, path):          # every path without a repeat, one step at a time
    yield path
    for v in graph[u]:
        if v not in path:
            yield from all_paths(graph, v, path + (v,))

def orders(graph, start):               # every order that a depth-first walk could give
    def visit(u, seen):
        results = set()
        for row in permutations(graph[u]):
            states = {seen + (u,)}
            for v in row:
                states = {t for s in states for t in ([s] if v in s else visit(v, s))}
            results |= states
        return results
    return visit(start, ())

directed = circles = wrong = 0
smallest = None
for n in range(1, 5):
    for bits in product((0, 1), repeat=n * n):
        graph = {u: [v for v in range(n) if bits[u * n + v]] for u in range(n)}
        directed += 1
        came, left = walk_calls(graph)
        assert walk_rope(graph) == (came, left)
        paths = {u: list(all_paths(graph, u, (u,))) for u in graph}
        # reached from 0: exactly the ends of all paths. With 0 first in the graph, they came before 0 was left
        assert {u for u in graph if came[u] < left[0]} == {p[-1] for p in paths[0]}
        for a in graph:                 # nested or apart, never half and half
            for b in graph:
                assert not came[a] < came[b] < left[a] < left[b]
        real = any(p[0] in graph[p[-1]] for u in graph for p in paths[u])
        found = find_cycle(graph)
        assert (found is not None) == real
        if not found:                   # everything is finished after what it leads to
            assert all(left[v] < left[u] for u in graph for v in graph[u])
        else:
            circles += 1
            assert found[0] == found[-1] and len(set(found)) == len(found) - 1
            assert all(b in graph[a] for a, b in zip(found, found[1:]))
        if n < 4 or not any(bits[i * n + i] for i in range(n)):     # an edge to itself changes no order
            valid = orders(graph, 0)
            assert tuple(push_all(graph, 0, "when taken")) in valid
            if tuple(push_all(graph, 0, "on the pile")) not in valid:
                wrong += 1
                if smallest is None or sum(bits) < smallest[0]:
                    smallest = (sum(bits), n, graph)
print(f"{directed:,} directed graphs with 1 to 4 vertices, {circles:,} have a circle: walk, times and circles are right")
assert smallest[1] == 4                 # none with three vertices
print(f"marked when put on the pile: no depth-first order in {wrong} graphs, the smallest has {smallest[1]} vertices and {smallest[0]} edges: {smallest[2]}")

def pieces(n, edges):
    group = list(range(n))
    for a, b in edges:
        group = [group[a] if g == group[b] else g for g in group]
    return len(set(group))

def by_chamber(names):                  # the common mistake: skip the parent chamber, not the passage
    at = {}
    for name in names:
        a, b = name.split("-")
        at.setdefault(a, []).append((name, b))
        at.setdefault(b, []).append((name, a))
    came, low, left, found, circle = {}, {}, set(), [], {"stroke": False, "gray": False}
    def visit(u, parent):
        came[u] = low[u] = len(came) + 1
        for name, v in at[u]:
            if v == parent:
                continue
            if v in came:
                circle["stroke"] = True                 # any chamber with a stroke counts
                circle["gray"] |= v not in left         # only a chamber with one stroke counts
                low[u] = min(low[u], came[v])
            else:
                visit(v, u)
                low[u] = min(low[u], low[v])
                if low[v] > came[u]:
                    found.append(name)
        left.add(u)
    for u in at:
        if u not in came:
            visit(u, None)
    return circle, found

undirected = missed = alarms = 0
for n in range(1, 5):
    pairs = [(a, b) for a in range(n) for b in range(a, n)]         # with a = b: a passage to itself
    for counts in product((0, 1, 2), repeat=len(pairs)):            # 0, 1 or 2 passages of each kind
        if any(c == 2 and a == b for c, (a, b) in zip(counts, pairs)):
            continue
        edges = [p for c, p in zip(counts, pairs) for _ in range(c)]
        undirected += 1
        names = [f"{a}-{b}" for a, b in edges]
        came, low, found = bridges(names)
        right = [names[i] for i in range(len(edges)) if pieces(n, edges[:i] + edges[i + 1:]) > pieces(n, edges)]
        assert sorted(found) == sorted(right)
        has_circle = len(edges) > n - pieces(n, edges)              # a forest has exactly (vertices - pieces) edges
        assert has_circle == (len(found) < len(edges))              # what isn't a bridge lies on a circle
        circle, dangerous = by_chamber(names)
        assert circle["stroke"] == has_circle
        missed += circle["gray"] != has_circle
        alarms += sorted(dangerous) != sorted(right)
print(f"{undirected:,} undirected graphs, with double passages and passages to themselves: bridges and circles are right")
print(f"skipping the parent chamber: {missed} circles missed if only gray counts, wrong bridges in {alarms:,} graphs")
