# A number on every sign: how many roses stand from here on. Then "the k-th name" is one walk. python3 step5.py
from step1 import FIRST, path
from step3 import lift_next

class Rose:
    __slots__ = ("name", "left", "right", "count")
    def __init__(self, name): self.name, self.left, self.right, self.count = name, None, None, 1

def count(node): return node.count if node else 0

def plant(root, name):
    signs = path(root, name)
    if signs and signs[-1].name == name: return root      # already here: no number changes
    for sign in signs: sign.count += 1
    if signs and name < signs[-1].name: signs[-1].left = Rose(name)
    elif signs: signs[-1].right = Rose(name)
    return root or Rose(name)

def dig_out(root, name):
    signs = path(root, name)
    if not signs or signs[-1].name != name: return root   # not here: no number changes
    for sign in signs: sign.count -= 1
    node, parent = signs[-1], signs[-2] if len(signs) > 1 else None
    if node.left and node.right:
        step = node.right
        while step.left: step.count -= 1; step = step.left     # the heir leaves this path
        heir = lift_next(node)
        heir.count = node.count
    else: heir = node.left or node.right
    if not parent: return heir
    if parent.left is node: parent.left = heir
    else: parent.right = heir
    return root

def kth(root, k):                                         # k = 1 is the first name
    while root:
        here = count(root.left) + 1
        if k == here: return root.name
        if k < here: root = root.left
        else: k, root = k - here, root.right              # skip the left side and this rose
    return None

def rank(root, name):                                     # how many names come before this one
    before = 0
    while root:
        if name <= root.name: root = root.left
        else: before, root = before + count(root.left) + 1, root.right
    return before

if __name__ == "__main__":
    root = None
    for name in FIRST + ["Lady Emma"]: root = plant(root, name)
    print("numbers:", *[f"{n} {path(root, n)[-1].count}" for n in FIRST], sep="  ")
    print("5th name:", kth(root, 5), "| before Peace:", rank(root, "Peace"), "| 9th name:", kth(root, 9))
    root = dig_out(root, "Peace")
    print("without Peace:", root.name, root.count, "| 5th name:", kth(root, 5))
