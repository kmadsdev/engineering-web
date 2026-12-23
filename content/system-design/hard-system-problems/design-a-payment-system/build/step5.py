# Step 5: at night three lists lie side by side: our book, our entries, and the file from the bank.
from collections import Counter
from bank import Bank
from step4 import Shop, open_books, pay

def night(db, bank):
    book = {n: c for n, c in db.execute("SELECT number, cents FROM slip WHERE state = 'yes'")}
    entries = dict(db.execute("SELECT number, SUM(cents) FROM entry WHERE account = 'bank owes us' GROUP BY number"))
    file = Counter()
    for number, cents in bank.file: file[number] += cents
    for number in sorted({*book, *entries, *file}):
        row = book.get(number, 0), entries.get(number, 0), file[number]
        if len(set(row)) > 1: yield number, *row

if __name__ == "__main__":
    db, bank, shop = open_books(), Bank(), Shop()
    for order in range(10_000): pay(db, bank, shop, f"{order}-1", 4290)
    print("differences on a good night:", len(list(night(db, bank))))
    bank.file.append(("stray-1", 4290))                         # the bank paid something that we never sent
    bank.file.remove(("17-1", 4290)); bank.file.append(("17-1", 2490))      # two digits swapped by hand
    with db: db.execute("DELETE FROM entry WHERE number = '43-1'")          # somebody "repaired" our entries
    print(f"{'slip':10}{'book':>8}{'entries':>9}{'bank':>8}")
    for number, *row in night(db, bank): print(f"{number:10}" + "{:8.2f}{:9.2f}{:8.2f}".format(*(c / 100 for c in row)))
