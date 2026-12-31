"""Floyd-Warshall on Ginevra's map: from everywhere to everywhere in three loops. python3 all_pairs.py"""
import random, sys
sys.path.insert(0, "build")
from step1 import INF, ROADS
from step2 import both_ways, dijkstra


def all_pairs(places, roads, middle_first=True):
    far = {(a, b): 0 if a == b else INF for a in places for b in places}
    for a, b, cost in roads:
        far[a, b] = far[b, a] = min(cost, far[a, b])
    for x in places:
        for y in places:
            for z in places:
                a, via, b = (y, x, z) if middle_first else (x, z, y)
                far[a, b] = min(far[a, b], far[a, via] + far[via, b])
    return far


if __name__ == "__main__":
    graph = both_ways(ROADS)
    far = all_pairs(graph, ROADS)
    print(f"{'':9}" + "".join(f"{b:>9}" for b in graph))
    for a in graph:
        print(f"{a:9}" + "".join(f"{far[a, b]:9}" for b in graph))
        assert all(far[a, b] == number for b, number in dijkstra(graph, a)[0].items())
    rng, wrong = random.Random(50), 0
    for _ in range(1000):
        roads = [(a, b, rng.randint(1, 20)) for a in range(12) for b in range(a) if rng.random() < .25]
        good = all_pairs(range(12), roads)
        town = {**{v: [] for v in range(12)}, **both_ways(roads)}
        assert all(good[0, b] == n for b, n in dijkstra(town, 0)[0].items())
        wrong += good != all_pairs(range(12), roads, False)
    print(f"1,000 random maps of 12 places: 'via' in the innermost loop is wrong on {wrong}")
