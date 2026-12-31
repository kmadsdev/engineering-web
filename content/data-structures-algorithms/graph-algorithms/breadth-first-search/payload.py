"""What lies in memory after each ring: the ring as numbers of 4 bytes, the marks as bits. And what a million marks take."""
import sys
import tracemalloc
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / "build"))
from step1 import graph

names = list(graph)
lists = [[names.index(f) for f in graph[n]] for n in names]
marks, ring, number = bytearray(2), [0], 0
marks[0] |= 1
while ring:
    print(f"ring {number}: {' '.join(names[v] for v in ring)}")
    print(f"  ring   {b''.join(v.to_bytes(4, 'little') for v in ring).hex(' ', 4)}")
    print(f"  marks  {marks.hex(' ')}   {marks[1]:08b} {marks[0]:08b}")
    following = []
    for u in ring:
        for v in lists[u]:
            if not marks[v >> 3] >> (v & 7) & 1:
                marks[v >> 3] |= 1 << (v & 7)
                following.append(v)
    ring, number = following, number + 1

million = 1_000_000
for title, build in (("bits", lambda: bytearray(million // 8)), ("a bytearray", lambda: bytearray(million)),
                     ("a list of ring numbers", lambda: [-1] * million), ("a set of numbers", lambda: set(range(million)))):
    tracemalloc.start()
    kept = build()
    size = tracemalloc.get_traced_memory()[0]
    tracemalloc.stop()
    print(f"{title:23} {size:12,} bytes, {8 * size / million:6.1f} bits per person")
