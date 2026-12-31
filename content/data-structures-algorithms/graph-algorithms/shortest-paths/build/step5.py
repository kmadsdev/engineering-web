"""Step 5: a map with 300 crossings, searched from the start, from both ends, and with a guess."""
import random
from heapq import heappop, heappush
from step1 import INF
from step2 import dijkstra, way
from step3 import a_star


def make_map(wide, high, seed=50, main=5):
    """Seconds per block: 10 to 30 on a street, 5 to 7 on every main-th line, which is a main road."""
    rng, graph = random.Random(seed), {(x, y): [] for y in range(high) for x in range(wide)}
    for x, y in graph:
        for v, line in (((x + 1, y), y), ((x, y + 1), x)):
            if v in graph:
                cost = 5 + int(rng.random() * 3) if line % main == 2 else 10 + int(rng.random() * 21)
                graph[x, y].append((v, cost))
                graph[v].append(((x, y), cost))
    return graph


def both_ends(graph, start, goal, into=None):
    """into: the same roads turned around. Needed as soon as there are one-way streets."""
    roads = graph, into or graph                     # the search from the goal drives backwards
    if start == goal:
        return 0, [start], [{start}, set()]
    number, back = ({start: 0}, {goal: 0}), ({}, {})
    circled, slips = (set(), set()), ([(0, start)], [(0, goal)])
    best, middle = INF, None
    while slips[0] and slips[1] and slips[0][0][0] + slips[1][0][0] < best:      # the rule for stopping
        side = 0 if slips[0][0][0] <= slips[1][0][0] else 1
        now, u = heappop(slips[side])
        if u in circled[side]:
            continue
        circled[side].add(u)
        for v, cost in roads[side][u]:
            if now + cost < number[side].get(v, INF):
                number[side][v], back[side][v] = now + cost, u
                heappush(slips[side], (now + cost, v))
                if now + cost + number[1 - side].get(v, INF) < best:
                    best, middle = now + cost + number[1 - side][v], v
    if middle is None:
        return INF, None, circled
    return best, way(back[0], start, middle) + way(back[1], goal, middle)[-2::-1], circled


def draw(wide, high, start, goal, circled, path):
    sign = lambda p: "S" if p == start else "H" if p == goal else "#" if p in path else "o" if p in circled else "."
    return ["".join(sign((x, y)) for x in range(wide)) for y in range(high)]


if __name__ == "__main__":
    wide, high, start, goal = 20, 15, (6, 8), (16, 5)
    town = make_map(wide, high)
    blocks = lambda p: 5 * (abs(p[0] - goal[0]) + abs(p[1] - goal[1]))
    seconds, came_from, circled = dijkstra(town, start, goal)
    a = seconds[goal], way(came_from, start, goal), circled
    total, path, (east, west) = both_ends(town, start, goal)
    b = total, path, east | west
    seconds, came_from, looked_from = a_star(town, start, goal, blocks)
    c = seconds[goal], way(came_from, start, goal), set(looked_from)
    print(f"{'Dijkstra':24}{'from both ends':24}{'A*':24}".rstrip())
    for row in zip(*(draw(wide, high, start, goal, seen, path) for _, path, seen in (a, b, c))):
        print("    ".join(row))
    print("".join(f"{f'{total} s, {len(seen)} circled':24}" for total, _, seen in (a, b, c)).rstrip())
