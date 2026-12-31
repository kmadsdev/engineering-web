# Level by level: a list with two ends instead of a rope. python3 step3.py
from collections import deque
from step1 import corner
from step2 import cave

def levels(root):
    waiting = deque([root] if root else [])      # new ones go to the end, the next one comes from the front
    order, most = [], len(waiting)
    while waiting:
        node = waiting.popleft()
        order.append(node.key)
        waiting.extend(child for child in (node.left, node.right) if child)
        most = max(most, len(waiting))
    return order, most

if __name__ == "__main__":
    print(*levels(corner())[0])
    order, most = levels(cave(1, 31))
    print(*order)
    print("on the list at once:", most, "of", len(order))
