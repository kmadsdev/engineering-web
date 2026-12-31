# All names from one up to, but without, another. The rest isn't read. python3 step4.py
from step1 import FIRST, garden

def between(root, first, last, read=None):                # first <= name < last, in order
    waiting = []
    while waiting or root:
        while root:
            if read is not None: read.append(root.name)
            if root.name < first: root = root.right       # this rose and its whole left side are too early
            else: waiting.append(root); root = root.left
        if not waiting: return
        root = waiting.pop()
        if root.name >= last: return                      # everything still waiting is later
        yield root.name
        root = root.right

if __name__ == "__main__":
    root, read = garden(FIRST + ["Lady Emma"]), []
    print("K to P:", *between(root, "K", "Q", read), sep="  ")
    print("signs read:", *read, sep="  ")
