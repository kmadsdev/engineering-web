"""Break it. python3 break.py first | negative | refuse | infinity"""
import sys
from ctypes import c_int32
from heapq import heappop, heappush
from step1 import INF, ROADS
from step2 import both_ways, dijkstra
from step4 import BATTERY


def careless(graph, start, goal, stop_when_written=False):
    """Dijkstra without two of its rules: it takes any road, and may stop at the first number of the goal."""
    number, circled, slips = {start: 0}, set(), [(0, start)]
    while slips:
        now, u = heappop(slips)
        if u in circled:
            continue
        circled.add(u)
        for v, cost in graph.get(u, ()):
            if v not in circled and now + cost < number.get(v, INF):
                number[v] = now + cost
                heappush(slips, (now + cost, v))
                if stop_when_written and v == goal:
                    return number
    return number


what = sys.argv[1] if len(sys.argv) == 2 else ""
if what == "first":
    print("Hospital:", careless(both_ways(ROADS), "Station", "Hospital", True)["Hospital"], "minutes")
elif what in ("negative", "refuse"):
    graph = {}
    for u, v, cost in BATTERY:
        graph.setdefault(u, []).append((v, cost))
    if what == "negative":
        print(careless(graph, "Station", None))
    else:
        try:
            print(dijkstra(graph, "Station"))
        except ValueError as error:
            print("step2.py says:", error)
elif what == "infinity":
    LARGEST = 2 ** 31 - 1                              # what fits into 4 bytes
    number = {"Station": 0, "Mill": LARGEST, "Harbor": LARGEST, "Lighthouse": LARGEST}
    for u, v, cost in (("Station", "Mill", 4), ("Harbor", "Lighthouse", 5)):
        total = c_int32(number[u] + cost).value        # cut to 4 bytes, as Java does
        if total < number[v]:
            number[v] = total
    print(number)
else:
    print(__doc__)
