# The check that everybody writes first, and a garden that it calls right. python3 wrong_check.py
from step1 import Rose, find
from step2 import in_order

def looks_right(node):                                    # wrong: it asks only the two children
    if not node: return True
    if node.left and node.left.name >= node.name: return False
    if node.right and node.right.name <= node.name: return False
    return looks_right(node.left) and looks_right(node.right)

def is_right(node, low=None, high=None):                  # right: it keeps every sign on the way
    if not node: return True
    if low is not None and node.name <= low: return False
    if high is not None and node.name >= high: return False
    return is_right(node.left, low, node.name) and is_right(node.right, node.name, high)

peace, iceberg, tuscany = Rose("Peace"), Rose("Iceberg"), Rose("Tuscany")
peace.left, peace.right, iceberg.right = iceberg, tuscany, Rose("Rosa Mundi")
print("asks the children:  ", looks_right(peace))
print("asks the whole way: ", is_right(peace))
print("in order:           ", *in_order(peace), sep="  ")
print("find Rosa Mundi:    ", find(peace, "Rosa Mundi"))
