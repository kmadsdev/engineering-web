# Exercise 1: the last name that isn't later than the one asked for. python3 ex1.py
from step1 import FIRST, garden

def up_to(root, name):
    best = None
    while root:
        if root.name == name: return name
        if root.name < name: best, root = root.name, root.right    # good, but perhaps there's a later one
        else: root = root.left
    return best

root = garden(FIRST)
for name in "Sally Holmes", "Peace", "Zzz", "Abraham Darby": print(f"up to {name:14}", up_to(root, name))
