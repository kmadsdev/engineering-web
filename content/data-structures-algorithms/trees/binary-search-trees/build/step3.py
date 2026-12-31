# A rose dies: no path behind it, one path, two paths. python3 step3.py
from step1 import FIRST, garden
from step2 import in_order

def dig_out(root, name):                                  # returns the rose at the gate
    parent, node = None, root
    while node and node.name != name:
        parent, node = node, node.left if name < node.name else node.right
    if not node: return root                              # not in this garden
    if node.left and node.right: heir = lift_next(node)   # two paths: the next name takes the place
    else: heir = node.left or node.right                  # one path or none: what's behind it moves up
    if not parent: return heir
    if parent.left is node: parent.left = heir
    else: parent.right = heir
    return root

def lift_next(node):
    parent, heir = node, node.right                       # one step right
    while heir.left: parent, heir = heir, heir.left       # then always left
    if parent is not node:
        parent.left = heir.right                          # the heir's own right side stays behind
        heir.right = node.right
    heir.left = node.left
    return heir

def show(root):                                           # the shape on one line
    if not root: return "-"
    return root.name if not (root.left or root.right) else f"{root.name}({show(root.left)} {show(root.right)})"

if __name__ == "__main__":
    root = garden(FIRST + ["Lady Emma"])
    print("before".ljust(21), show(root))
    for name, why in ("Zéphirine", "no path"), ("Mermaid", "one path"), ("Peace", "two paths"):
        root = dig_out(root, name)
        print(f"{name:10} {why:10}", show(root))
    print(*in_order(root), sep=", ")
