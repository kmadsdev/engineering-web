# Exercise 1: does Vikram's list say whether one chamber lies behind another? python3 ex1.py
from step1 import CAVE, walk

came, left = walk(CAVE, "Arch")

def behind(a, b):                       # is b behind a, on the way that they took?
    return came[a] < came[b] and left[b] < left[a]

for a, b in [("Bell", "Drum"), ("Bell", "Fern"), ("Drum", "Bell"), ("Echo", "Grotto"), ("Bell", "Bell")]:
    print(f"{b} behind {a}: {behind(a, b)}")
