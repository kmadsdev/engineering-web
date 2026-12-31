# An export of 2,800 bookings, 500 at a time, while three customers change something.
# Run: python3 export.py     (SQLite in a temporary folder)
import os
import sqlite3
import tempfile
from collections import Counter

NAMES = ("Ada Anouk Basti Bela Cosmin Dunja Emil Fenna Gusti Hedda Ilja Jakob Kalle Liv "
         "Mirja Nuri Olga Piet Quinn Rosa Selma Tarek Ulla Valentin Wanda Xaver Yara Zeno").split()
PAGE = 500
CHANGES = {1: ("DELETE FROM booking WHERE name = ? AND class = ?", ("Ada", 17)),
           2: ("INSERT INTO booking VALUES (?, ?)", ("Abel", 101)),
           3: ("DELETE FROM booking WHERE name = ? AND class = ?", ("Zeno", 3))}


def by_offset(db):
    page = 0
    while rows := db.execute("SELECT name, class FROM booking ORDER BY name, class LIMIT ? OFFSET ?",
                             (PAGE, page * PAGE)).fetchall():
        yield rows
        page += 1


def by_key(db, last=("", 0)):
    while rows := db.execute("SELECT name, class FROM booking WHERE (name, class) > (?, ?) "
                             "ORDER BY name, class LIMIT ?", (*last, PAGE)).fetchall():
        yield rows
        last = rows[-1]


def one_photo(db):
    db.execute("BEGIN")                 # the first SELECT fixes what this connection sees
    try:
        yield from by_key(db)
    finally:
        db.execute("COMMIT")


def export(way, show=False):
    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, "trips.db")
        customers = sqlite3.connect(path, isolation_level=None)
        customers.execute("PRAGMA journal_mode = WAL")
        customers.execute("CREATE TABLE booking (name TEXT, class INTEGER, PRIMARY KEY (name, class)) WITHOUT ROWID")
        customers.execute("BEGIN")
        customers.executemany("INSERT INTO booking VALUES (?, ?)", [(n, c) for n in NAMES for c in range(1, 101)])
        customers.execute("COMMIT")
        before = set(customers.execute("SELECT * FROM booking"))
        reader = sqlite3.connect(path, isolation_level=None)
        written = []
        for number, rows in enumerate(way(reader), 1):
            written += rows
            if show:
                text = [f"{name} {c}" for name, c in (rows[0], rows[-1])]
                print(f"   page {number}: {len(rows):3} rows, {text[0]} to {text[1]}")
            if number in CHANGES:
                customers.execute(*CHANGES[number])
        after = set(customers.execute("SELECT * FROM booking"))
        reader.close()
        customers.close()
    count = Counter(written)
    return dict(rows=len(written), table=len(after), missing=sorted(before & after - set(written)),
                twice=sorted(r for r in count if count[r] > 1), new_seen=("Abel", 101) in count,
                gone_seen=[r for r in (("Ada", 17), ("Zeno", 3)) if r in count])


if __name__ == "__main__":
    for way in (by_offset, by_key, one_photo):
        print(way.__name__)
        r = export(way, show=way is not one_photo)
        words = lambda rows: ", ".join(f"{n} {c}" for n, c in rows) or "none"
        print(f"   file: {r['rows']:,} rows, table at the end: {r['table']:,}")
        print(f"   missing: {words(r['missing'])}   twice: {words(r['twice'])}   "
              f"left, but in the file: {words(r['gone_seen'])}")
