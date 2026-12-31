# Who wins if the table has an end that Veit respects? All 120 orders of the five pumpkins.
from collections import Counter
from functools import cmp_to_key
from itertools import permutations
from step1 import ENTRIES, oksana
from step2 import quirin
from step3 import wins

def careful_veit(row, better):              # step 1 with one more look: is there a place left?
    best = 0
    for i in range(1, len(row)):
        if better(row[i], row[best]):
            best = i
    row[0], row[best] = row[best], row[0]
    for i in range(2, len(row)):
        j = i
        while j > 0 and better(row[i], row[j - 1]):
            j -= 1
        row.insert(j, row.pop(i))
    return row

for name, judge in (("Oksana", oksana), ("Quirin", quirin)):
    veit = Counter(careful_veit(list(p), judge)[0].name for p in permutations(ENTRIES))
    python = Counter(sorted(p, key=cmp_to_key(wins(judge)))[0].name for p in permutations(ENTRIES))
    assert veit == python and (name == "Oksana" or len(set(veit.values())) == 1)
    print(f"{name}: first prizes with the careful Veit {dict(sorted(veit.items()))}, "
          f"with Python's sorted {dict(sorted(python.items()))}")
