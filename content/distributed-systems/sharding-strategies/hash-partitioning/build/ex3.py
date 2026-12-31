# Exercise 3: 64 pieces are too few. Go to 128 without mixing everything: each piece splits in two.
from step1 import crc16
keys = [f"cart:{i}" for i in range(100_000)]
moves, wrong = 0, 0
for key in keys:
    h = crc16(key.encode())
    old, new = h % 64, h % 128
    moves += old != new
    wrong += new not in (old, old + 64)             # one more bit of the hash decides
print(f"changed their piece: {moves / len(keys):.1%}, landed anywhere else than in p or p + 64: {wrong}")
assert wrong == 0
