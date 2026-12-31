"""Exercise 2: take a key away from a strip with room."""
from step1 import FLATS, KEYS
from step2 import strip
from step4 import Roomy

def remove(roomy, u, v):
    first, last = roomy.start[u], roomy.start[u] + roomy.used[u] - 1
    for at in range(first, last + 1):
        if roomy.targets[at] == v:
            roomy.targets[at], roomy.targets[last] = roomy.targets[last], -1   # the last key fills the hole
            roomy.used[u] -= 1
            return True
    return False                                           # there was no such key

roomy = Roomy(strip(FLATS, KEYS))
print("before", roomy.row(3), "| key of 6 taken away:", remove(roomy, 3, 6), "| after", roomy.row(3))
print("once more:", remove(roomy, 3, 6), "| from flat 5, which has none:", remove(roomy, 5, 0))
