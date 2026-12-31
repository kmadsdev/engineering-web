"""Two stations: which one is nearer, for every place, in one search."""
from heapq import heappop, heappush
from step1 import INF, ROADS
from step2 import both_ways


def nearest(graph, starts):
    minutes, sent_by = {s: 0 for s in starts}, {s: s for s in starts}
    slips = sorted((0, s) for s in starts)
    while slips:
        now, u = heappop(slips)
        if now > minutes[u]:
            continue
        for v, cost in graph[u]:
            if now + cost < minutes.get(v, INF):
                minutes[v], sent_by[v] = now + cost, sent_by[u]
                heappush(slips, (now + cost, v))
    return {v: (sent_by[v], minutes[v]) for v in minutes}


for place, answer in nearest(both_ways(ROADS), ["Station", "Bridge"]).items():
    print(place, *answer)
