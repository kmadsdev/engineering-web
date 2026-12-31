# The fault that takes hours: a folder is added up before its parts are. python3 sums.py
class Folder:
    def __init__(self, name, own, left=None, right=None):
        self.name, self.own, self.left, self.right, self.total = name, own, left, right, own

def add_up(folder, parent_first):
    if folder is None:
        return 0
    parts = [part for part in (folder.left, folder.right) if part]
    if parent_first:                             # wrong: takes totals that nobody has computed yet
        folder.total = folder.own + sum(part.total for part in parts)
    for part in parts:
        add_up(part, parent_first)
    if not parent_first:                         # right: the parts are finished
        folder.total = folder.own + sum(part.total for part in parts)
    return folder.total

def home():                                      # own = MB of the files that lie directly in it
    return Folder("home", 1, Folder("work", 2, Folder("old", 5)), Folder("photos", 3, Folder("cave", 40), Folder("zoo", 20)))

if __name__ == "__main__":
    for parent_first in (True, False):
        tree = home()
        add_up(tree, parent_first)
        print("parent first:  " if parent_first else "children first:",
              *(f"{f.name} {f.total}" for f in (tree, tree.left, tree.left.left, tree.right, tree.right.left, tree.right.right)))
