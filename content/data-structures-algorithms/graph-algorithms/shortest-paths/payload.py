"""Ginevra's map as three arrays, and one slip as the bytes of a heap entry."""
import struct
import sys
sys.path.insert(0, "build")
from step1 import ROADS
from step2 import both_ways

NAMES = ["Station", "Mill", "Church", "Quarry", "Farm", "Market", "Bridge", "Hospital"]
graph, offsets, targets, costs = both_ways(ROADS), [0], [], []
for name in NAMES:
    for v, cost in graph[name]:
        targets.append(NAMES.index(v))
        costs.append(cost)
    offsets.append(len(targets))
print("places   ", " ".join(f"{i} {n}" for i, n in enumerate(NAMES)))
print("offsets  ", *offsets)
print("targets  ", *targets)
print("minutes  ", *costs)
print("row of Church:", ", ".join(f"{NAMES[t]} {c}" for t, c in zip(targets[offsets[2]:offsets[3]], costs[offsets[2]:offsets[3]])))
size = 4 * (len(offsets) + len(targets) + len(costs))
print(f"4 x ({len(offsets)} + {len(targets)} + {len(costs)}) = {size} bytes for the map")
slip = struct.pack("<Q", 7 << 32 | 2)
print("slip 'Church, 7 minutes' as one number of 8 bytes:", 7 << 32 | 2, "=", slip.hex(" "))
assert struct.pack("<Q", 9 << 32 | 2) > slip and (9 << 32 | 2) > (7 << 32 | 5) > (7 << 32 | 2)
assert size == 4 * (9 + 20 + 20)
