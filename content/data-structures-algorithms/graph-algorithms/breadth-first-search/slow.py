"""The search of step 1, check by check. Times are set: 8 ns to take one person out, 1 ns per check."""
import sys
from collections import deque
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / "build"))
from step1 import graph

names = list(graph)
start, clock, checks = "Adebayo", 0, 0
ring, queue, asked = {start: 0}, deque([start]), {}
paths = {start: 1}
print(" time  out      checks  new in the queue        queue afterwards (ring)     marks   0123456789")
print(f"{clock:3} ns  {'-':8} {0:6}  {start:22}  {'A0':26}  {'':6}  {'1000000000'}")
while queue:
    person = queue.popleft()
    new = []
    for friend in graph[person]:
        if friend not in ring:
            ring[friend] = ring[person] + 1
            queue.append(friend)
            new.append(friend)
        if ring[friend] == ring[person] + 1:
            paths[friend] = paths.get(friend, 0) + paths[person]
    checks += len(graph[person])
    clock += 8 + len(graph[person])
    held = {ring[p] for p in queue}
    assert len(held) <= 2 and [ring[p] for p in queue] == sorted(ring[p] for p in queue)
    bits = "".join("1" if n in ring else "0" for n in names)
    line = " ".join(f"{p[0]}{ring[p]}" for p in queue) or "empty"
    print(f"{clock:3} ns  {person:8} {len(graph[person]):6}  {' '.join(new) or '-':22}  {line:26}  {'':6}  {bits}")
print(f"{checks} checks, {len(ring) - 1} of them found somebody new. Shortest ways to Fenna: {paths['Fenna']}, to Jurek: {paths['Jurek']}")
assert clock == 10 * 8 + 30 * 1 == 110
