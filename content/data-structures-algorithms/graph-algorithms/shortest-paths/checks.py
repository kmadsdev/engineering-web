"""Every small graph, and thousands of random ones, against a program that lists all ways.

python3 checks.py small      all one-way maps of 3 and of 4 places, no road below zero
python3 checks.py negative   roads below zero: the smallest map on which circling early is wrong
python3 checks.py explode    maps on which the forgiving version of Dijkstra needs 2 to the power of n steps
python3 checks.py guess      A* with four kinds of guess
python3 checks.py ends       the search from both ends with two rules for stopping
"""
import random
import sys
from heapq import heappop, heappush
from itertools import permutations, product
sys.path.insert(0, "build")
from step1 import INF
from step2 import dijkstra, both_ways, way
from step3 import a_star
from step4 import bellman_ford
from step5 import both_ends


def all_ways(graph, start):
    """No cleverness: walk every way that visits no place twice, and keep the cheapest."""
    best = {start: 0}
    def walk(u, cost, seen):
        for v, more in graph[u]:
            if not seen >> v & 1:
                if cost + more < best.get(v, INF): best[v] = cost + more
                walk(v, cost + more, seen | 1 << v)
    walk(start, 0, 1 << start)
    return best


def maps(n, lengths):
    """All one-way maps with n places: each possible road is missing or has one of the lengths."""
    pairs = [(u, v) for u in range(n) for v in range(n) if u != v]
    for costs in product((None,) + lengths, repeat=len(pairs)):
        roads = [(u, v, c) for (u, v), c in zip(pairs, costs) if c is not None]
        graph = [[] for _ in range(n)]
        for u, v, c in roads: graph[u].append((v, c))
        yield roads, dict(enumerate(graph))


def right_way(roads, came_from, numbers, start):
    """Following came_from from every place costs exactly its number."""
    cost = {(u, v): c for u, v, c in roads}
    for v in numbers:
        if v != start:
            path = way(came_from, start, v)
            if sum(cost[a, b] for a, b in zip(path, path[1:])) != numbers[v]: return False
    return True


def small():
    for n, lengths in ((2, (0, 1, 2, 3)), (3, (0, 1, 2, 3)), (4, (0, 1))):
        count = 0
        for roads, graph in maps(n, lengths):
            count += 1
            best = all_ways(graph, 0)
            numbers, came_from, circled = dijkstra(graph, 0)
            assert numbers == best and circled == set(best) and right_way(roads, came_from, numbers, 0)
            numbers, came_from, loop = bellman_ford(roads or [(0, 0, 0)], 0)
            assert loop is None and {v: c for v, c in numbers.items() if c < INF} == best
        print(f"{n} places, lengths {', '.join(map(str, lengths))} or no road: {count:7,} maps, three programs agree on all")


def blind(graph, start, forgiving=False):
    """Dijkstra that doesn't look for negative roads. Forgiving: a place may be worked through again."""
    numbers, circled, slips, taken = {start: 0}, set(), [(0, start)], 0
    while slips:
        now, u = heappop(slips)
        if now > numbers[u] or u in circled: continue
        taken += 1
        if not forgiving: circled.add(u)
        for v, cost in graph[u]:
            if v not in circled and now + cost < numbers.get(v, INF):
                numbers[v] = now + cost
                heappush(slips, (now + cost, v))
    return numbers, taken


def paying_loop(roads, n):
    """Is there a loop below zero that can be reached from 0? Tries all loops."""
    cost, reach = {(u, v): c for u, v, c in roads}, {0}
    for _ in range(n): reach |= {v for u, v, _ in roads if u in reach}
    for k in range(2, n + 1):
        for ring in permutations(range(n), k):
            steps = list(zip(ring, ring[1:] + ring[:1]))
            if ring[0] in reach and all(s in cost for s in steps) and sum(cost[s] for s in steps) < 0: return True
    return False


def negative():
    count, loops, wrong, first, lifted = 0, 0, 0, None, 0
    for n, lengths in ((2, (-2, -1, 0, 1, 2)), (3, (-2, -1, 0, 1, 2))):
        for roads, graph in maps(n, lengths):
            count += 1
            numbers, came_from, loop = bellman_ford(roads or [(0, 0, 0)], 0)
            pays = paying_loop(roads, n)
            assert (loop is not None) == pays
            if pays:
                loops += 1
                cost = {(u, v): c for u, v, c in roads}
                assert loop[0] == loop[-1] and sum(cost[s] for s in zip(loop, loop[1:])) < 0
                continue
            best = all_ways(graph, 0)
            assert {v: c for v, c in numbers.items() if c < INF} == best == blind(graph, 0, True)[0]
            lift, _, elsewhere = bellman_ford(roads + [("top", v, 0) for v in range(n)], "top")
            if elsewhere is None:                       # Johnson: lift every road, then Dijkstra may be used
                high = {u: [(v, c + lift[u] - lift[v]) for v, c in graph[u]] for u in graph}
                assert all(c >= 0 for u in high for _, c in high[u])
                assert {v: c - lift[0] + lift[v] for v, c in dijkstra(high, 0)[0].items()} == best
                lifted += 1
            early = blind(graph, 0)[0]
            if early != best:
                wrong += 1
                size = n, len(roads), sum(abs(c) for _, _, c in roads)
                place = max(v for v in best if early[v] != best[v])
                if first is None or size < first[0]: first = size, roads, place, early[place], best[place]
    print(f"{count:,} maps of 2 and 3 places with lengths from -2 to 2")
    print(f"a paying loop that can be reached from the start in {loops:,}: Bellman-Ford reports each one, and no other")
    print(f"the other {count - loops:,}: Bellman-Ford is always right, circling early is wrong on {wrong:,}")
    print(f"no paying loop anywhere in {lifted:,}: with lifted roads Dijkstra is right on all of them")
    (_, k, _), roads, place, early, best = first
    print(f"smallest of them: {k} roads", ", ".join(f"{u} to {v}: {c}" for u, v, c in roads))
    print(f"  circling early says {early} for place {place}, right is {best}")


def explode():
    print("pairs of roads   places   with circles   without circles")
    for k in (2, 4, 8, 12, 16):
        graph = {("x", i): [] for i in range(k + 1)}
        for i in range(k):
            big = 2 ** (k - i)
            graph["x", i] = [(("x", i + 1), 0), (("a", i), big)]
            graph["a", i] = [(("x", i + 1), -2 * big)]
        numbers, taken = blind(graph, ("x", 0), True)
        assert numbers["x", k] == sum(2 ** (k - i) - 2 * 2 ** (k - i) for i in range(k))
        print(f"{k:14}{len(graph):9}{blind(graph, ('x', 0))[1]:15}{taken:18,}")


def town(rng):
    """A random town: places on a plane, each road costs at least its straight length."""
    n = rng.randint(4, 14)
    spot = [(rng.random() * 20, rng.random() * 20) for _ in range(n)]
    length = lambda a, b: ((spot[a][0] - spot[b][0]) ** 2 + (spot[a][1] - spot[b][1]) ** 2) ** .5
    roads = [(a, b, int(length(a, b)) + 1 + rng.randrange(8)) for a in range(n) for b in range(a) if rng.random() < .4]
    return n, {**{v: [] for v in range(n)}, **both_ways(roads)}, length


def closing(graph, start, goal, guess):
    """A* that never looks at a circled place again."""
    numbers, circled, slips = {start: 0}, set(), [(guess(start), 0, start)]
    while slips:
        _, now, u = heappop(slips)
        if u in circled: continue
        circled.add(u)
        if u == goal: return now
        for v, cost in graph[u]:
            if v not in circled and now + cost < numbers.get(v, INF):
                numbers[v] = now + cost
                heappush(slips, (now + cost + guess(v), now + cost, v))
    return INF


def guesses():
    rng, count = random.Random(50), 0
    wrong = {name: [0, 0] for name in ("straight line, rounded down", "never too much, but jumping", "straight line times 1.5", "straight line times 3")}
    for _ in range(20000):
        n, graph, length = town(rng)
        goal, true = n - 1, dijkstra(graph, n - 1)[0]
        right = true.get(0, INF)
        dice = [rng.random() for _ in range(n)]
        kinds = (lambda v: int(length(v, goal)), lambda v: dice[v] * true.get(v, 99), lambda v: 1.5 * length(v, goal), lambda v: 3 * length(v, goal))
        count += 1
        line = {v: kinds[0](v) for v in graph}          # A* is Dijkstra on roads of length cost - guess(u) + guess(v)
        leaning = {u: [(v, c - line[u] + line[v]) for v, c in graph[u]] for u in graph}
        assert all(c >= 0 for u in leaning for _, c in leaning[u])
        assert dijkstra(leaning, 0)[0].get(goal, INF) + line[0] == right
        for name, guess in zip(wrong, kinds):
            wrong[name][0] += a_star(graph, 0, goal, guess)[0].get(goal, INF) != right
            wrong[name][1] += closing(graph, 0, goal, guess) != right
    four = {"S": [("X", 1), ("C", 3)], "X": [("C", 1)], "C": [("G", 3)], "G": []}      # admissible, not consistent
    held = lambda v: 4 if v == "X" else 0
    assert a_star(four, "S", "G", held)[0]["G"] == 5 and closing(four, "S", "G", held) == 6
    print(f"{count:,} random towns, wrong answers of A*")
    print(f"{'the guess':32}{'step 3':>8}{'circled is final':>19}")
    for name, (a, b) in wrong.items(): print(f"{name:32}{a:8,}{b:19,}")


def ends():
    def first_touch(graph, start, goal, circled_twice):
        """Stops too early: at the first place that has a number, or a circle, from both ends."""
        number, circled, slips = ({start: 0}, {goal: 0}), (set(), set()), ([(0, start)], [(0, goal)])
        while slips[0] and slips[1]:
            side = 0 if slips[0][0][0] <= slips[1][0][0] else 1
            now, u = heappop(slips[side])
            if u in circled[side]: continue
            circled[side].add(u)
            if circled_twice and u in circled[1 - side]: return number[0][u] + number[1][u]
            for v, cost in graph[u]:
                if now + cost < number[side].get(v, INF):
                    number[side][v] = now + cost
                    heappush(slips[side], (now + cost, v))
                    if not circled_twice and v in number[1 - side]: return number[0][v] + number[1][v]
        return INF
    def leaning(graph, start, goal, to_goal, from_start):
        """Both ends with a guess: (guess to the goal - guess from the start) / 2 for all places. Counted in halves."""
        p = {v: to_goal(v) - from_start(v) for v in graph}
        number, circled, slips, best = ({start: 0}, {goal: 0}), (set(), set()), ([(0, start)], [(0, goal)]), INF
        while slips[0] and slips[1] and slips[0][0][0] + slips[1][0][0] < best:
            side = 0 if slips[0][0][0] <= slips[1][0][0] else 1
            now, u = heappop(slips[side])
            if u in circled[side]: continue
            circled[side].add(u)
            for v, cost in graph[u]:
                new = now + 2 * cost + (p[v] - p[u] if side == 0 else p[u] - p[v])
                assert new >= now
                if new < number[side].get(v, INF):
                    number[side][v] = new
                    heappush(slips[side], (new, v))
                    best = min(best, new + number[1 - side].get(v, INF))
        return (best + p[start] - p[goal]) / 2 if best < INF else INF
    rng, coin, count, wrong = random.Random(50), random.Random(51), 0, [0, 0, 0, 0, 0, 0]
    for _ in range(20000):
        n, graph, length = town(rng)
        one_way, into = {v: [] for v in graph}, {v: [] for v in graph}
        for u in graph:
            for v, cost in graph[u]:
                if coin.random() < .6: one_way[u].append((v, cost)); into[v].append((u, cost))
        there = dijkstra(one_way, 0)[0].get(n - 1, INF)
        wrong[4] += both_ends(one_way, 0, n - 1, into)[0] != there
        wrong[5] += both_ends(one_way, 0, n - 1)[0] != there
        tilt = leaning(graph, 0, n - 1, lambda v: int(length(v, n - 1)), lambda v: int(length(0, v)))
        right = dijkstra(graph, 0)[0].get(n - 1, INF)
        total, path, _ = both_ends(graph, 0, n - 1)
        assert path is None or total == sum(dict(graph[a])[b] if len(dict(graph[a])) == len(graph[a]) else 0 for a, b in zip(path, path[1:]))
        count += 1
        for i, answer in enumerate((first_touch(graph, 0, n - 1, False), first_touch(graph, 0, n - 1, True), total, tilt)):
            wrong[i] += answer != right
    print(f"{count:,} random towns, wrong answers when the search stops ...")
    for name, k in zip(("at the first place with two numbers", "at the first place with two circles", "when the two smallest slips add up to the best way", "the same rule, both sides with half a guess", "the same rule, one-way streets, roads turned around", "the same rule, one-way streets, forgotten to turn"), wrong):
        print(f"  {name:52}{k:6,}")
    bypass = both_ways([("S", "X", 5), ("X", "H", 5), ("S", "A", 3), ("A", "B", 3), ("B", "H", 3)])
    print("S-X-H costs 10, S-A-B-H costs 9. Two circles say", first_touch(bypass, "S", "H", True), "and the right rule says", both_ends(bypass, "S", "H")[0])


if __name__ == "__main__":
    jobs = {"small": small, "negative": negative, "explode": explode, "guess": guesses, "ends": ends}
    if sys.argv[1:] and sys.argv[1] in jobs: jobs[sys.argv[1]]()
    else: print(__doc__)
