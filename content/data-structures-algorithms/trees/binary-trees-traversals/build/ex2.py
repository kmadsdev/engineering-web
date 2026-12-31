# Exercise 2: the nearest chamber with water, level by level and in pre-order. python3 ex2.py
from collections import deque
from step2 import cave

WATER = {3, 24}

def search(root, front):                         # taken from the front: level by level. From the end: pre-order
    waiting, looked = deque([(root, 0)]), 0
    while waiting:
        node, steps = waiting.popleft() if front else waiting.pop()
        looked += 1
        if node.key in WATER:
            return f"chamber {node.key}, steps down {steps}, chambers looked at {looked}"
        ways = (node.left, node.right) if front else (node.right, node.left)
        waiting.extend((way, steps + 1) for way in ways if way)

print("level by level:", search(cave(1, 31), True))
print("pre-order:     ", search(cave(1, 31), False))
