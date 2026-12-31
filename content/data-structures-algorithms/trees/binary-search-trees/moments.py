# One rose comes, one is looked for, one dies: what a server core does, and when. python3 moments.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step1 import garden, plant

FAR, NEAR = 100, 1                                        # ns: a node from main memory, a node or a write in the cache
root, clock, seen = garden([50, 30, 70, 20, 40, 60, 80]), 0, set()

def read(node):
    global clock
    clock += NEAR if node.name in seen else FAR
    seen.add(node.name)
    return node

def say(what, change="-"): print(f"{clock:4} ns  {what:52} {change}")

print("  after  what the program sees                                what it writes")
for name in 35, 65:
    node = root
    while node:
        read(node)
        side = "left" if name < node.name else "right"
        after = getattr(node, side)
        say(f"{name} at {node.name}: {side}, {'empty' if not after else 'on to ' + str(after.name)}")
        node = after
    if name == 35:
        plant(root, name); clock += 2 * NEAR; seen.add(35); say("35 gets the free place", "node 35, 40.left = 35")
gone, parent, heir = read(root), root.right, root.right.left
say("50 has two children"); read(parent); read(heir)
assert heir.left is None and heir.right is None
say("one right to 70, left to 60, no further left")
parent.left = heir.right; clock += NEAR; say("60 lets go of its old place", "70.left = none")
heir.left, heir.right = gone.left, gone.right; clock += 2 * NEAR; say("60 takes both sides of 50", "60.left = 30, 60.right = 70")
root = heir; clock += NEAR; say("the gate leads to 60", "root = 60")
assert clock == 5 * FAR + 1 + 2 + 1 + 2 + 4 * NEAR        # five nodes from far away, everything else from the cache
