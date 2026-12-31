# Step 2: a first rule for the eggs. The guest crosses out her line and writes what the host has.
from collections import Counter
from itertools import combinations, permutations, product
from step1 import NAMES

def all_orders():
    """Everybody meets everybody once: 6 meetings, in each order, and either of the two can be the guest."""
    for order in permutations(combinations(NAMES, 2)):
        for turned in product([False, True], repeat=6):
            yield [(b, a) if t else (a, b) for (a, b), t in zip(order, turned)]

if __name__ == "__main__":
    results = Counter()
    for meetings in all_orders():
        eggs = {"Alma": 3, "Berit": 2, "Corinna": 3, "Dagny": 4}
        for guest, host in meetings:
            eggs[guest] = eggs[host]
        left = set(eggs.values())
        results[f"all have {left.pop()}" if len(left) == 1 else "books differ"] += 1
    total = sum(results.values())
    for result, n in sorted(results.items()):
        print(f"{result:<13}{n:7,} of {total:,} orders {n / total:7.1%}")
