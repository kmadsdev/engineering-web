"""Step 2: Dijkstra. Always go on from the smallest number that has no circle yet."""
from heapq import heappop, heappush
from step1 import INF, ROADS


def both_ways(roads):
    graph = {}
    for a, b, cost in roads:
        graph.setdefault(a, []).append((b, cost))
        graph.setdefault(b, []).append((a, cost))
    return graph


def dijkstra(graph, start, goal=None):
    minutes, came_from = {start: 0}, {}
    circled, slips = set(), [(0, start)]
    while slips:
        now, u = heappop(slips)            # the smallest number of all
        if u in circled:
            continue                       # an old slip: u got a better number since
        circled.add(u)
        if u == goal:
            break                          # circled, so final
        for v, cost in graph.get(u, ()):
            if cost < 0:
                raise ValueError(f"{u} to {v} costs {cost}: Dijkstra can't use that")
            if now + cost < minutes.get(v, INF):
                minutes[v], came_from[v] = now + cost, u
                heappush(slips, (now + cost, v))
    return minutes, came_from, circled


def way(came_from, start, goal):
    places = [goal]
    while places[-1] != start:
        if places[-1] not in came_from:
            return None                    # nobody ever got there
        places.append(came_from[places[-1]])
    return places[::-1]


if __name__ == "__main__":
    town = both_ways(ROADS)
    minutes, came_from, circled = dijkstra(town, "Station", "Hospital")
    print(minutes["Hospital"], "minutes:", " - ".join(way(came_from, "Station", "Hospital")))
    print("circled:", len(circled), "of", len(town))
