"""The tall truck: on each road hangs a bridge or cable. Which way lets the tallest truck through?"""
from heapq import heappop, heappush
from step2 import both_ways, way

HEIGHTS = [("Station", "Mill", 3.8), ("Station", "Church", 3.2), ("Mill", "Church", 4.5), ("Church", "Market", 4.0),
           ("Mill", "Market", 3.5), ("Market", "Hospital", 4.2), ("Church", "Bridge", 3.0), ("Bridge", "Hospital", 4.4)]


def tallest(graph, start, goal):
    height, came_from, slips = {start: 99}, {}, [(-99, start)]      # heapq gives the smallest, so minus
    while slips:
        now, u = heappop(slips)
        if -now < height[u]:
            continue
        if u == goal:
            return height[u], way(came_from, start, goal)
        for v, limit in graph[u]:
            through = min(-now, limit)                  # a way is as high as its lowest place
            if through > height.get(v, 0):
                height[v], came_from[v] = through, u
                heappush(slips, (-through, v))


print(*tallest(both_ways(HEIGHTS), "Station", "Hospital"))
