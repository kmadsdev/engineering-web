# The western corner of the cave: seven chambers, one walk, three moments. python3 step1.py
class Node:
    def __init__(self, key, left=None, right=None):
        self.key, self.left, self.right = key, left, right

def corner():
    return Node(4, Node(2, Node(1), Node(3)), Node(6, Node(5), Node(7)))

def walk(node, before, between, after):
    if node is None:                             # no passage here
        return
    before(node.key)                             # on arriving
    walk(node.left, before, between, after)
    between(node.key)                            # the left side is done
    walk(node.right, before, between, after)
    after(node.key)                              # both sides are done

if __name__ == "__main__":
    lamps_up, chart, lamps_down = [], [], []
    walk(corner(), lamps_up.append, chart.append, lamps_down.append)
    print("before,  lamps up:  ", *lamps_up)
    print("between, map:       ", *chart)
    print("after,   lamps down:", *lamps_down)
