# Exercise 4: two fields and a counter, read without a lock. Which words are needed? Run: python3 ex4.py
from itertools import combinations
from step2 import results
from step3 import any_order

WRITER = ["v = 1", "jars = 42", "label = 7", "v = 2"]            # an odd v means: somebody is writing
READER = ["r1 = v", "r2 = jars", "r3 = label", "r4 = v"]

def torn(marked):                                                # both looks at v agree on an even number, and the pair is mixed
    lines = [s + (" release" if s in WRITER else " acquire") if s in marked else s for s in WRITER + READER]
    for end in map(dict, results("; ".join(lines[:4]) + " | " + "; ".join(lines[4:]), any_order)):
        whole = {0: (0, 0), 2: (42, 7)}.get(end["r1"])
        if end["r1"] == end["r4"] and whole and (end["r2"], end["r3"]) != whole: return True
    return False

assert torn([])
for size in range(9):
    enough = [c for c in combinations(WRITER + READER, size) if not torn(c)]
    if enough: break
print(f"fewest words: {size} of 8, in {len(enough)} way")
for c in enough: print("\n".join(f"  {s} {'release' if s in WRITER else 'acquire'}" for s in c))
