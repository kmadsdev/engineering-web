"""Step 4: Bellman-Ford. Roads may give something back, and a loop that pays forever is reported."""
import sys
from math import log
from step1 import INF


def bellman_ford(roads, start):
    """One-way roads (from, to, cost). Returns numbers, came_from, and a paying loop or None."""
    cost_to = {place: INF for a, b, _ in roads for place in (a, b)}
    cost_to[start], came_from = 0, {}
    for _ in range(len(cost_to)):                    # one round more than any honest way has roads
        changed = None
        for u, v, cost in roads:
            if cost_to[u] + cost < cost_to[v] - 1e-12:      # 1e-12: rounding isn't a profit
                cost_to[v], came_from[v], changed = cost_to[u] + cost, u, v
        if changed is None:
            return cost_to, came_from, None
    for _ in cost_to:                                # still changing: walk back into the loop ...
        changed = came_from[changed]
    loop = [changed]
    while len(loop) == 1 or loop[-1] != changed:     # ... and once around it
        loop.append(came_from[loop[-1]])
    return cost_to, came_from, loop[::-1]


BATTERY = [("Station", "Lake", 3), ("Station", "Pass", 5), ("Pass", "Lake", -4), ("Lake", "Village", 2)]
RATES = {("dollar", "euro"): 0.90, ("euro", "dollar"): 1.10, ("euro", "pound"): 0.85, ("pound", "euro"): 1.16,
         ("pound", "dollar"): 1.32, ("dollar", "pound"): 0.75}

if __name__ == "__main__":
    if sys.argv[1:] == ["money"]:
        roads = [(a, b, -log(rate)) for (a, b), rate in RATES.items()]
        _, _, loop = bellman_ford(roads, "dollar")
        money = 1000.0
        for a, b in zip(loop, loop[1:]):
            money *= RATES[a, b]
            print(f"{a} to {b} at {RATES[a, b]:.2f}: {money:8.2f}")
    else:
        cost_to, came_from, loop = bellman_ford(BATTERY, "Station")
        print(cost_to, "loop:", loop)
        print(bellman_ford(BATTERY + [("Village", "Pass", 1)], "Station")[2])
