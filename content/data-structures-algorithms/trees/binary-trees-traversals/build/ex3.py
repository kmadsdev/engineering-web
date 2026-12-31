# Exercise 3: two trees, the same pre-order and the same post-order. python3 ex3.py
from step1 import Node, walk

for name, tree in (("only a left child: ", Node(1, Node(2))), ("only a right child:", Node(1, None, Node(2)))):
    before, between, after = [], [], []
    walk(tree, before.append, between.append, after.append)
    print(name, "pre-order", *before, "| post-order", *after, "| in-order", *between)
