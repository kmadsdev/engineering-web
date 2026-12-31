"""The search on Ginevra's map, step by step, with the heap as it lies in memory.
python3 slow.py          Dijkstra
python3 slow.py guess    A* with the straight line as guess
"""
import sys
from heapq import heappop, heappush
sys.path.insert(0, "build")
from step1 import INF, ROADS
from step2 import both_ways
from step3 import crow


def steps(graph, start, goal, guess):
    """Yields (place, its number, [(neighbor, old, new)], heap, old slips thrown away before it)."""
    minutes, circled, slips, old = {start: 0}, set(), [(guess(start), 0, start)], []
    while slips:
        _, now, u = heappop(slips)
        if u in circled:
            old.append((now, u))
            continue
        circled.add(u)
        news = []
        if u != goal:
            for v, cost in graph[u]:
                if now + cost < minutes.get(v, INF):
                    news.append((v, minutes.get(v), now + cost))
                    minutes[v] = now + cost
                    heappush(slips, (now + cost + guess(v), now + cost, v))
        yield u, now, news, list(slips), old
        old = []
        if u == goal: return


if __name__ == "__main__":
    guess = crow if sys.argv[1:] == ["guess"] else lambda place: 0
    print(f"{'circled':13}{'written or crossed out':38}heap, as it lies in memory")
    pushed = thrown = 0
    for u, now, news, heap, old in steps(both_ways(ROADS), "Station", "Hospital", guess):
        thrown += len(old)
        pushed += len(news)
        words = ", ".join(f"{v} {new}" if was is None else f"{v} {was} to {new}" for v, was, new in news) or "-"
        slip = lambda s: f"{s[0]}{s[2][0] if s[2] != 'Market' else 'K'}"
        print(f"{u + ' ' + str(now):13}{words:38}{' '.join(map(slip, heap)) or 'empty'}" + "".join(f"   (before: old slip {t}{p[0] if p != 'Market' else 'K'})" for t, p in old))
    print(f"{pushed + 1} slips written, {thrown} thrown away as old, {len(heap)} left in the heap")
