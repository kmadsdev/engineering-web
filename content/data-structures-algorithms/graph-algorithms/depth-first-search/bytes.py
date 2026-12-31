# The state of the walk in bytes, at the moment when the circle is found. python3 bytes.py
import struct, sys
from os.path import abspath, dirname, join
sys.path.insert(0, join(dirname(abspath(__file__)), "build"))
from step2 import SHOP

names = list(SHOP)
offsets, targets = [0], []
for u in names:
    targets += [names.index(v) for v in SHOP[u]]
    offsets.append(len(targets))
color, following, rope = [0] * 7, offsets[:-1], [0]     # following: the place in targets to read next
color[0] = 1
while True:
    u = rope[-1]
    v = targets[following[u]]
    following[u] += 1
    if color[v] == 1:
        break
    color[v] = 1
    rope.append(v)
packed = bytes(sum(color[i + j] << 2 * j for j in range(4) if i + j < 7) for i in (0, 4))
ints = lambda values: struct.pack(f"<{len(values)}I", *values).hex(" ", 4)
print("offsets  ", *offsets)
print("targets  ", *targets)
print("color    ", packed.hex(" "))
print("following", ints(following))
print("rope     ", ints(rope))
n, m = 1_000_000, 16_000_000
print(f"large graph: color {n // 4:,} bytes, following {4 * n:,}, rope at most {4 * n:,}, the graph itself {4 * (n + 1) + 4 * m:,}")
