# Exercise 1: how many chambers, how many levels, how many dead ends? python3 ex1.py
from step1 import corner
from step2 import cave, corridor

def measure(node):
    if node is None:
        return 0, 0, 0                           # chambers, levels, leaves of nothing
    a, b = measure(node.left), measure(node.right)
    leaf = node.left is None and node.right is None
    return a[0] + b[0] + 1, max(a[1], b[1]) + 1, 1 if leaf else a[2] + b[2]

if __name__ == "__main__":
    for name, tree in (("corner", corner()), ("cave", cave(1, 31)), ("corridor of 5", corridor(5)), ("nothing", None)):
        print(name, *measure(tree))
