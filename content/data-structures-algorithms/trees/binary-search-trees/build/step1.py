# A garden that grows by a rule: plant a rose, find a rose. python3 step1.py
class Rose:
    __slots__ = ("name", "left", "right")                 # three fields and no others
    def __init__(self, name):
        self.name, self.left, self.right = name, None, None

def path(root, name):                                     # the signs that a visitor reads, first to last
    signs = []
    while root:
        signs.append(root)
        if name == root.name: break
        root = root.left if name < root.name else root.right
    return signs

def find(root, name):
    signs = path(root, name)
    return signs[-1] if signs and signs[-1].name == name else None

def plant(root, name):                                    # returns the rose at the gate
    signs = path(root, name)
    if not signs: return Rose(name)                       # an empty garden
    last = signs[-1]
    if name < last.name: last.left = Rose(name)
    elif name > last.name: last.right = Rose(name)        # equal: it's already here
    return root

FIRST = ["Peace", "Iceberg", "Tuscany", "Charlotte", "Mermaid", "Rosa Mundi", "Zéphirine"]

def garden(names):
    root = None
    for name in names: root = plant(root, name)
    return root

if __name__ == "__main__":
    root = garden(FIRST)
    print("signs on Lady Emma's way:", *[r.name for r in path(root, "Lady Emma")], sep="  ")
    root = plant(root, "Lady Emma")
    print("left of Mermaid stands now:", find(root, "Mermaid").left.name)
    print("Sally Holmes:", find(root, "Sally Holmes"), "after", len(path(root, "Sally Holmes")), "signs")
