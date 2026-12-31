# From west to east without a rope: a thread leads back (Morris, 1979). python3 step4.py
from step2 import cave, corridor

def west_to_east(node, visit):
    laid = 0
    while node:
        if node.left is None:                    # nothing on the left: this one is next
            visit(node.key)
            node = node.right                    # a passage down, or a thread back up
            continue
        last = node.left                         # the last chamber of the left side
        while last.right and last.right is not node:
            last = last.right
        if last.right is None:                   # first time here: lay the thread, go down
            last.right = node
            laid += 1
            node = node.left
        else:                                    # we came back on the thread: take it away
            last.right = None
            visit(node.key)
            node = node.right
    return laid

if __name__ == "__main__":
    tree, first, second = cave(1, 31), [], []
    print("threads laid and taken away:", west_to_east(tree, first.append))
    west_to_east(tree, second.append)
    print(*first)
    print("in order:", first == list(range(1, 32)), "| the same a second time:", first == second)
    deep = []
    west_to_east(corridor(1000), deep.append)
    print("corridor of 1000, first and last visited:", deep[0], deep[-1])
