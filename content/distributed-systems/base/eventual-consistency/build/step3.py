# Step 3: a rule that doesn't care about the order. Each line carries its date and its writer, the later one wins.
from collections import Counter
from itertools import product
from step1 import NAMES
from step2 import all_orders

def later(x, y):                       # (date, writer, text): compared from left to right
    return max(x, y)

def meet(book, other):
    for line in set(book) | set(other):
        both = [b[line] for b in (book, other) if line in b]
        book[line] = other[line] = later(both[0], both[-1])

if __name__ == "__main__":
    old, two, four = ("1950-01-01", "Grandma", "3 eggs"), ("2026-04-12", "Berit", "2 eggs"), ("2026-04-19", "Dagny", "4 eggs")
    results = Counter()
    for meetings in all_orders():
        books = {"Alma": {"eggs": old}, "Berit": {"eggs": two}, "Corinna": {"eggs": old}, "Dagny": {"eggs": four}}
        for a, b in meetings:
            meet(books[a], books[b])
        results[" ".join(sorted({books[n]["eggs"][2] for n in NAMES}))] += 1
    print("what the four books say, over all orders:", dict(results))

    for x, y, z in product([old, two, four], repeat=3):
        assert later(x, y) == later(y, x)                          # who is the guest doesn't matter
        assert later(later(x, y), z) == later(x, later(y, z))      # who met first doesn't matter
        assert later(x, x) == x                                    # meeting twice changes nothing
    print("the three laws hold for these 27 triples")
