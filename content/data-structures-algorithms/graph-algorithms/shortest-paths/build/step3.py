"""Step 3: A*. The same search, but every slip also carries a guess for the rest of the way."""
from heapq import heappop, heappush
from math import dist
from step1 import INF, ROADS
from step2 import both_ways, way

KM = {"Station": (0, 0), "Mill": (2, 2), "Church": (4.2, 0), "Quarry": (-4, -1.5), "Farm": (-5, 1.8),
      "Market": (7.2, 3.6), "Bridge": (10.4, -1), "Hospital": (12, 0)}


def crow(place):
    """Straight to the hospital at 1 km a minute, the most that any road allows. Rounded down."""
    return int(dist(KM[place], KM["Hospital"]) + 1e-9)


def a_star(graph, start, goal, guess):
    minutes, came_from, looked_from = {start: 0}, {}, []
    slips = [(guess(start), 0, start)]
    while slips:
        _, now, u = heappop(slips)         # the smallest sum of number and guess
        if now > minutes[u]:
            continue                       # an old slip
        looked_from.append(u)
        if u == goal:
            break
        for v, cost in graph.get(u, ()):
            if now + cost < minutes.get(v, INF):
                minutes[v], came_from[v] = now + cost, u
                heappush(slips, (now + cost + guess(v), now + cost, v))
    return minutes, came_from, looked_from


if __name__ == "__main__":
    town = both_ways(ROADS)
    rumor = lambda place: 5 if place == "Bridge" else crow(place)
    for name, guess in (("no guess", lambda place: 0), ("as the crow flies", crow), ("a rumor about the bridge", rumor)):
        minutes, came_from, looked_from = a_star(town, "Station", "Hospital", guess)
        print(f"{name}: {minutes['Hospital']} minutes, from {len(looked_from)} places:", ", ".join(looked_from))
