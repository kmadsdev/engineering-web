"""How many crossings do five searches circle on one map? Same 200 questions for all, same answers.
python3 count.py          map of 100 x 100 crossings, every 5th line a main road
python3 count.py slips    old slips against the number of roads per crossing, random maps
"""
import random
import sys
sys.path.insert(0, "build")
from hierarchy import contract, query
from step2 import dijkstra
from step3 import a_star
from step5 import both_ends, make_map

SIDE = 100


def landmarks(graph, spots):
    """The numbers from a few crossings to all others, worked out once."""
    tables = [dijkstra(graph, s)[0] for s in spots]
    def guess_to(goal):
        ends = [table[goal] for table in tables]
        return lambda v: max(abs(table[v] - end) for table, end in zip(tables, ends))
    return guess_to


def compare():
    rng, graph = random.Random(50), make_map(SIDE, SIDE)
    last = SIDE - 1
    guess_to = landmarks(graph, [(0, 0), (0, last), (last, 0), (last, last)])
    up, added = contract(graph)
    names = ["Dijkstra", "from both ends", "A*, columns + rows", "A*, 4 landmarks", "contraction hierarchy"]
    work = dict.fromkeys(names, 0)
    for _ in range(200):
        a, b = [(rng.randrange(SIDE), rng.randrange(SIDE)) for _ in "ab"]
        numbers, _, circled = dijkstra(graph, a, b)
        total, _, two = both_ends(graph, a, b)
        crow, _, seen = a_star(graph, a, b, lambda v: 5 * (abs(v[0] - b[0]) + abs(v[1] - b[1])))
        alt, _, seen4 = a_star(graph, a, b, guess_to(b))
        high, sides = query(up, a, b)
        assert numbers[b] == total == crow[b] == alt[b] == high
        for name, k in zip(names, (len(circled), sum(map(len, two)), len(seen), len(seen4), sum(map(len, sides)))): work[name] += k
    print(f"{len(graph):,} crossings, {sum(map(len, graph.values())) // 2:,} roads, {added:,} shortcuts for the hierarchy")
    for name, k in work.items(): print(f"{name:24}{k / 200:8,.0f} circled{work['Dijkstra'] / k:8.1f} times fewer")


def old_slips():
    """n crossings, d one-way roads out of each to random places, random lengths."""
    n = 20000
    print("roads per crossing   slips written per crossing   thrown away as old")
    for d in (2, 3, 4, 8, 16, 32, 64):
        rng = random.Random(d)
        graph = {u: [(rng.randrange(n), rng.random()) for _ in range(d)] for u in range(n)}
        written, reached = slips(graph, 0)
        print(f"{d:18}{written / reached:29.2f}{100 * (written - reached) / written:19.0f} %")
    graph = make_map(150, 150)
    written, reached = slips(graph, (75, 75))
    print(f"{'the street map':>18}{written / reached:29.2f}{100 * (written - reached) / written:19.0f} %")


def slips(graph, start):
    from heapq import heappop, heappush
    number, circled, heap, written = {start: 0}, set(), [(0, start)], 1
    while heap:
        now, u = heappop(heap)
        if u in circled: continue
        circled.add(u)
        for v, cost in graph[u]:
            if now + cost < number.get(v, float("inf")):
                number[v] = now + cost
                written += 1
                heappush(heap, (now + cost, v))
    return written, len(circled)


if __name__ == "__main__":
    if sys.argv[1:] == ["slips"]: old_slips()
    elif not sys.argv[1:]: compare()
    else: print(__doc__)
