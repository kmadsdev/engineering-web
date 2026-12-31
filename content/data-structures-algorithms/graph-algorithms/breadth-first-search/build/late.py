"""Fenna's mistake: marked when their turn comes, not when they're queued."""
from collections import deque
from step1 import graph


def late(graph, start):
    ring, queue, queued = {}, deque([(start, 0)]), 1
    while queue:
        person, number = queue.popleft()
        if person in ring:               # an old slip: throw it away
            continue
        ring[person] = number            # marked only now
        for friend in graph[person]:
            if friend not in ring:
                queue.append((friend, number + 1))
                queued += 1
    return ring, queued


if __name__ == "__main__":
    ring, queued = late(graph, "Adebayo")
    print(f"{len(ring)} families, {queued} slips, Jurek in ring {ring['Jurek']}")
