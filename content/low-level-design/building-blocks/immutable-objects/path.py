# The way to one item among a million: its number in base 32, and the bytes that a change copies.
# Run: python3 path.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step3 import SharedList

ITEM = 417_043
digits = [ITEM // 32 ** level % 32 for level in (3, 2, 1, 0)]
assert digits == [12, 23, 8, 19]                                    # by hand
assert 12 * 32 ** 3 + 23 * 32 ** 2 + 8 * 32 + 19 == ITEM
print(f"{ITEM:,} in base 32: {digits}")
print("in bits:", " ".join(f"{d:05b}" for d in digits))

old = SharedList.of([1999] * 1_000_000)
new = old.replaced(ITEM, 1799)
a, b, total = old.root, new.root, 0
for level, place in enumerate(digits, 1):
    same = sum(x is y for x, y in zip(a, b))
    size = sys.getsizeof(b); total += size
    print(f"level {level}: place {place:2} of {len(b)}, {size} bytes copied, {same} places lead to the same thing")
    a, b = a[place], b[place]
print(f"copied in all: {total:,} bytes, a plain list has {sys.getsizeof([1999] * 1_000_000):,}")
by_hand = 32 * 1 + (1_024 - 32) * 2 + (32_768 - 1_024) * 3 + (1_000_000 - 32_768) * 4
print(f"nodes made by a million appends, one by one: {by_hand:,}, built from the bottom up: {31_250 + 977 + 31 + 1:,}")
print()
print("places  levels  places copied")
for width in (2, 4, 8, 16, 32, 64, 128, 1024):
    levels = 1
    while width ** levels < 1_000_000: levels += 1
    print(f"{width:6}{levels:8}{width * levels:15,}")
