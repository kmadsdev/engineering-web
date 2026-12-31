"""Roadworks: Church to Bridge takes 10 minutes today."""
from step1 import ROADS
from step2 import both_ways, dijkstra, way

roads = [(a, b, 10 if (a, b) == ("Church", "Bridge") else cost) for a, b, cost in ROADS]
minutes, came_from, _ = dijkstra(both_ways(roads), "Station")
print(minutes["Hospital"], way(came_from, "Station", "Hospital"))
