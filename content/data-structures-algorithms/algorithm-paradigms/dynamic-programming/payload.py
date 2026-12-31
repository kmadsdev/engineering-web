# The bag as it lies in memory: numbers of 4 bytes, row after row. python3 payload.py
import struct, sys
sys.path.insert(0, __file__.rpartition("/")[0] + "/build" if "/" in __file__ else "build")
from step5 import THINGS, fill

table = fill(THINGS, 7)
memory = b"".join(struct.pack("<8i", *row) for row in table)
print(len(memory), "bytes for", len(memory) // 4, "cells")
for i, name in enumerate(["nothing", *(t[0] for t in THINGS)]):
    row = memory[32 * i:32 * i + 32]
    print(f"{32 * i:3} {name:7}", " ".join(row[k:k + 4].hex() for k in range(0, 32, 4)))
place = lambda i, c: (i * 8 + c) * 4
print("cheese at 7 kg: byte", place(3, 7), "reads byte", place(2, 7), "and byte", place(2, 2))
assert struct.unpack_from("<i", memory, place(3, 7))[0] == 14
