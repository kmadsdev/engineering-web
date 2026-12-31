# Exercise 3: which bookings overlap 14:00 to 14:30? Every sign knows the latest end behind it. python3 ex3.py
import random

class Booking:
    def __init__(self, start, end): self.start, self.end, self.latest, self.left, self.right = start, end, end, None, None

def book(root, start, end):                               # sorted by start. An equal start goes to the right
    node = root
    while node:
        node.latest = max(node.latest, end)
        side = "left" if start < node.start else "right"
        if not getattr(node, side): setattr(node, side, Booking(start, end)); return root
        node = getattr(node, side)
    return Booking(start, end)

def overlapping(root, start, end, read):                  # a booking that ends at 14:00 doesn't overlap one from 14:00
    found, todo = [], [root]
    while todo:
        node = todo.pop()
        if not node: continue
        read.append(node)
        if node.latest <= start: continue                 # everything behind this sign is over by then
        if node.start < end:                              # else this one and its right side begin too late
            if node.end > start: found.append((node.start, node.end))
            todo.append(node.right)
        todo.append(node.left)
    return sorted(found)

root, dice, plain = None, random.Random(20), []
for _ in range(10_000):                                   # minutes of a year, each booking 15 to 90 minutes long
    start = dice.randrange(525_600); plain.append((start, start + dice.randrange(15, 91)))
    root = book(root, *plain[-1])
for _ in range(500):
    a = dice.randrange(525_600); b = a + dice.randrange(1, 200)
    assert overlapping(root, a, b, []) == sorted(x for x in plain if x[0] < b and x[1] > a)
day, read = 200 * 1440, []
found = overlapping(root, day + 14 * 60, day + 14 * 60 + 30, read)
print("found:", *[f"{s % 1440 // 60}:{s % 60:02} to {e % 1440 // 60}:{e % 60:02}" for s, e in found], sep="  ")
print(f"{len(read)} of {len(plain):,} signs read")
