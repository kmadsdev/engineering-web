# The same walk with a rope of our own instead of calls. python3 step2.py
from step1 import Node, corner

def cave(low, high):                             # a perfect tree, numbered from west to east
    if low > high:
        return None
    middle = (low + high) // 2
    return Node(middle, cave(low, middle - 1), cave(middle + 1, high))

def corridor(chambers):                          # each chamber has only a left passage
    node = None
    for key in range(chambers, 0, -1):
        node = Node(key, node)
    return node

def walk(root, before, between, after):
    rope = [[root, 0]] if root else []           # a knot: which chamber, and what is done there
    most = len(rope)
    while rope:
        knot = rope[-1]
        node, done = knot
        knot[1] += 1
        if done == 0:
            before(node.key)
            way = node.left
        elif done == 1:
            between(node.key)
            way = node.right
        else:
            after(node.key)
            rope.pop()
            way = None
        if way:
            rope.append([way, 0])
            most = max(most, len(rope))
    return most                                  # the most knots at any moment

if __name__ == "__main__":
    a, b, c = [], [], []
    print("knots in the corner:  ", walk(corner(), a.append, b.append, c.append))
    print("before", *a, "| between", *b, "| after", *c)
    ignore = lambda key: None
    print("knots in the cave:    ", walk(cave(1, 31), ignore, ignore, ignore), "for 31 chambers")
    print("knots in the corridor:", walk(corridor(1000), ignore, ignore, ignore), "for 1000 chambers")
