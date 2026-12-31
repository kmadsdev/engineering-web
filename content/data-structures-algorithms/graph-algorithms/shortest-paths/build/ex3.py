"""A turn that isn't allowed: whoever comes from the Mill may not turn into the Bridge road at the Church."""
from step1 import ROADS
from step2 import both_ways, dijkstra

BANNED = {("Mill", "Church", "Bridge")}
town = both_ways(ROADS)

# A vertex is now "at this place, coming from there".
turns = {("Station", None): [((v, "Station"), cost) for v, cost in town["Station"]]}
for before in town:
    for here, _ in town[before]:
        turns[here, before] = [((v, here), cost) for v, cost in town[here] if (before, here, v) not in BANNED]

minutes, _, _ = dijkstra(turns, ("Station", None))
best = {}
for (place, _), now in minutes.items():
    best[place] = min(now, best.get(place, now))
print("Bridge:", best["Bridge"], " Church:", best["Church"], " Hospital:", best["Hospital"])
print(len(town), "places became", len(turns), "vertices")
