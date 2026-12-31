from step1 import NAMES, active
from step2 import holes

today = active ^ (1 << 3 | 1 << 8)             # Davi writes again, Ines stops
changed = active ^ today
print("changed:", [NAMES[p] for p in holes(changed)])
print("new:", [NAMES[p] for p in holes(changed & today)])
print("gone:", [NAMES[p] for p in holes(changed & active)])
assert today ^ changed == active               # the same XOR takes it back
