# Step 4: Berit doesn't want the eel in aspic. First she tears the page out, then she writes "gone" on it.
from collections import Counter
from step1 import NAMES
from step2 import all_orders
from step3 import meet

ASPIC = ("1950-01-01", "Grandma", "eel in aspic")
GONE = ("2026-04-12", "Berit", None)                               # a line without a text: gone

def readable(book):
    return {line: text for line, (_, _, text) in book.items() if text is not None}

if __name__ == "__main__":
    for title, change in [("page torn out", {}), ("page marked gone", {"aspic": GONE})]:
        results = Counter()
        for meetings in all_orders():
            books = {n: {"aspic": ASPIC} for n in NAMES}
            books["Berit"] = dict(change)
            for a, b in meetings:
                meet(books[a], books[b])
            results[sum("aspic" in readable(books[n]) for n in NAMES)] += 1
        for n, orders in results.items():
            print(f"{title:<17} {n} of 4 books show the aspic, in {orders:,} of 46,080 orders")
