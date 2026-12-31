# All names in order, and the neighbors of any name. python3 step2.py
from step1 import FIRST, find, garden

def in_order(root):                                       # left side, the rose itself, right side
    waiting = []                                          # roses whose left side we're in
    while waiting or root:
        while root: waiting.append(root); root = root.left
        root = waiting.pop()
        yield root.name
        root = root.right

def next_name(root, name):                                # the first name later than this one
    best = None
    while root:
        if name < root.name: best, root = root, root.left      # a candidate: is there an earlier one?
        else: root = root.right
    return best and best.name

def previous_name(root, name):                            # the mirror image
    best = None
    while root:
        if name > root.name: best, root = root, root.right
        else: root = root.left
    return best and best.name

if __name__ == "__main__":
    root = garden(FIRST + ["Lady Emma"])
    print(*in_order(root), sep=", ")
    for name in "Peace", "Mermaid", "Sally Holmes", "Charlotte":
        print(f"{name:13} previous: {previous_name(root, name)!s:11} next: {next_name(root, name)}")
