"""Break it: mark a person when their turn comes, not when they're queued."""
import sys
from collections import deque
from late import late
from step1 import graph
from step3 import make_town


def early(graph, start):
    ring, queue, queued = {start: 0}, deque([start]), 1
    while queue:
        person = queue.popleft()
        for friend in graph[person]:
            if friend not in ring:
                ring[friend] = ring[person] + 1
                queue.append(friend)
                queued += 1
    return ring, queued


def late_and_blind(graph, start):
    ring, queue, queued = {}, deque([(start, 0)]), 1
    while queue:
        person, number = queue.popleft()
        ring.setdefault(person, number)  # marked, but every slip is worked through
        for friend in graph[person]:
            if friend not in ring:
                queue.append((friend, number + 1))
                queued += 1
    return ring, queued


def yard(side):
    """A square of side x side places, each one joined to its neighbors."""
    return {(x, y): [(a, b) for a, b in ((x + 1, y), (x, y + 1), (x - 1, y), (x, y - 1))
                     if 0 <= a < side and 0 <= b < side] for x in range(side) for y in range(side)}


if __name__ == "__main__":
    nets = {"ten families": (graph, "Adebayo"), "yard, 5 x 5": (yard(5), (0, 0)), "yard, 10 x 10": (yard(10), (0, 0))}
    print("slips in the queue    people    early     late  late and blind")
    for name, (net, start) in nets.items():
        results = [f(net, start) for f in (early, late, late_and_blind)]
        assert results[0][0] == results[1][0] == results[2][0]      # all three are right
        print(f"{name:20} {len(net):7} {results[0][1]:8} {results[1][1]:8} {results[2][1]:15,}")
    town = dict(enumerate(make_town(20_000, 16)))
    a, b = early(town, 0), late(town, 0)
    assert a[0] == b[0]
    print(f"{'town of 20,000':20} {len(town):7} {a[1]:8} {b[1]:8} {'not tried':>15}")
