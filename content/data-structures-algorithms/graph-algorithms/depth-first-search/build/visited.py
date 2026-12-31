# The fault that takes hours: one mark instead of two, and the rope alone. python3 visited.py
import sys
from step2 import SHOP, find_cycle

def one_mark(graph):                    # "seen before" is taken for a circle
    seen, alarms = set(), []
    def visit(u):
        seen.add(u)
        for v in graph[u]:
            if v in seen:
                alarms.append(f"{u} -> {v}")
            else:
                visit(v)
    for u in graph:
        if u not in seen:
            visit(u)
    return alarms

def rope_only(graph, start):            # right, but it forgets which vertices are finished
    visits, on_rope = 0, set()
    def visit(u):
        nonlocal visits
        visits += 1
        on_rope.add(u)
        for v in graph[u]:
            if v in on_rope:
                raise ValueError("circle")
            visit(v)
        on_rope.remove(u)
    visit(start)
    return visits

def diamonds(k):                        # 0 -> 1 and 2 -> 3 -> 4 and 5 -> 6 ...
    graph = {3 * k: []}
    for i in range(0, 3 * k, 3):
        graph.update({i: [i + 1, i + 2], i + 1: [i + 3], i + 2: [i + 3]})
    return graph

if __name__ == "__main__":
    repaired = {**SHOP, "discount": []}
    print("The repaired shop, which has no circle")
    print("  one mark reports:  ", ", ".join(one_mark(repaired)))
    print("  two marks report:  ", find_cycle(repaired))
    print("Chains of diamonds: visits with the rope alone, and with two marks")
    for k in (1, 2, 5, 10, 16):
        visits = rope_only(diamonds(k), 0)
        assert visits == 4 * 2 ** k - 3
        print(f"  {k:2} diamonds: {visits:7,} against {3 * k + 1}")
