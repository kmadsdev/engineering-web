from bisect import bisect_left
from step4 import club

lists, cards = club()
row = cards["brazil"].to_bytes(125_000, "little")
STEP = 256                                     # bytes = 2,048 places

directory = [0]                                # holes before each step
for i in range(0, len(row), STEP):
    directory.append(directory[-1] + bin(int.from_bytes(row[i:i + STEP], "little")).count("1"))

def rank(place):                               # holes below this place
    start = place // 8 // STEP * STEP
    rest = int.from_bytes(row[start:start + STEP], "little") & ((1 << place - start * 8) - 1)
    return directory[start // STEP] + bin(rest).count("1")

in_order = sorted(lists["brazil"])
for place in [0, 1, 2_047, 2_048, 654_321, 999_999]:
    assert rank(place) == bisect_left(in_order, place)
print("Brazilians below 654,321:", rank(654_321), " directory:", len(directory), "numbers")
