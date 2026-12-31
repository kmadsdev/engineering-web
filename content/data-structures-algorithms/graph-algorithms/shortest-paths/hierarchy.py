"""Contraction hierarchies in small: remove the unimportant crossings first, and leave a shortcut
where a best way led through them. For maps whose roads cost the same in both directions.
python3 hierarchy.py    builds one for a map of 900 crossings and compares 2,000 answers with Dijkstra
"""
import random
import sys
from heapq import heapify, heappop, heappush
sys.path.insert(0, "build")
from step1 import INF
from step2 import dijkstra
from step5 import make_map


def detour(left, u, goals, limit, without):
    """Numbers from u among the crossings that are left, without one of them. Stops beyond limit."""
    number, circled, slips, open_goals = {u: 0}, set(), [(0, u)], set(goals)
    while slips and open_goals:
        now, x = heappop(slips)
        if now > limit: break
        if x in circled: continue
        circled.add(x)
        open_goals.discard(x)
        for v, cost in left[x].items():
            if v != without and now + cost < number.get(v, INF):
                number[v] = now + cost
                heappush(slips, (now + cost, v))
    return number


def shortcuts(left, u):
    """The shortcuts needed if u goes: pairs of its neighbors whose best way led through u."""
    around, need = list(left[u].items()), []
    for i, (a, first) in enumerate(around):
        later = around[i + 1:]
        if later:
            number = detour(left, a, [b for b, _ in later], first + max(c for _, c in later), u)
            need += [(a, b, first + c) for b, c in later if number.get(b, INF) > first + c]
    return need


def contract(graph):
    left = {u: {} for u in graph}
    for u in graph:
        for v, cost in graph[u]: left[u][v] = min(cost, left[u].get(v, INF))
    gone, up, added = dict.fromkeys(graph, 0), {}, 0
    price = lambda u: len(shortcuts(left, u)) - len(left[u]) + gone[u]      # new roads - old roads, and spread out
    line = [(price(u), u) for u in graph]
    heapify(line)
    while line:
        _, u = heappop(line)
        now = price(u)
        if line and now > line[0][0]:                                      # its price rose meanwhile: back in line
            heappush(line, (now, u))
            continue
        need = shortcuts(left, u)
        up[u] = dict(left[u])                                              # all neighbors left are more important
        for v in left.pop(u):
            del left[v][u]
            gone[v] += 1
        for a, b, cost in need:
            if cost < left[a].get(b, INF):
                added += b not in left[a]
                left[a][b] = left[b][a] = cost
    return up, added


def query(up, start, goal):
    """Both ends search upward only. The answer is the best place that both have reached."""
    number, circled, best = ({start: 0}, {goal: 0}), (set(), set()), INF
    for side, slips in ((0, [(0, start)]), (1, [(0, goal)])):
        while slips and slips[0][0] < best:
            now, u = heappop(slips)
            if u in circled[side]: continue
            circled[side].add(u)
            best = min(best, now + number[1 - side].get(u, INF))
            for v, cost in up[u].items():
                if now + cost < number[side].get(v, INF):
                    number[side][v] = now + cost
                    heappush(slips, (now + cost, v))
    return best, circled


if __name__ == "__main__":
    rng, graph = random.Random(50), make_map(30, 30)
    up, added = contract(graph)
    roads = sum(map(len, graph.values())) // 2
    print(f"{len(graph)} crossings, {roads:,} roads, {added} shortcuts added")
    places, work = list(graph), [0, 0]
    for _ in range(2000):
        a, b = rng.choice(places), rng.choice(places)
        numbers, _, circled = dijkstra(graph, a, b)
        answer, (one, two) = query(up, a, b)
        assert answer == numbers[b]
        work[0] += len(circled)
        work[1] += len(one) + len(two)
    print(f"2,000 questions, the same answers. Circled on average: Dijkstra {work[0] / 2000:.0f}, hierarchy {work[1] / 2000:.0f}")
