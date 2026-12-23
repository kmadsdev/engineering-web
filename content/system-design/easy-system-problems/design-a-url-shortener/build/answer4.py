# Exercise 4: count clicks in memory, write them down in groups. Run: python3 answer4.py
import collections, os, sqlite3, tempfile

def book():
    db = sqlite3.connect(os.path.join(tempfile.mkdtemp(), "clicks.db"))
    db.execute("CREATE TABLE clicks (n INTEGER PRIMARY KEY, total INTEGER NOT NULL)")
    db.execute("INSERT INTO clicks VALUES (812, 0)")
    db.commit()
    return db

def write(db, counts):
    with db:
        db.executemany("UPDATE clicks SET total = total + ? WHERE n = ?", [(c, n) for n, c in counts.items()])
    counts.clear()

for group in (1, 1000):
    db, counts, commits = book(), collections.Counter(), 0
    for click in range(1, 4501):             # killed after click 4,500: what's in memory is gone
        counts[812] += 1
        if click % group == 0:
            write(db, counts)
            commits += 1
    total = db.execute("SELECT total FROM clicks").fetchone()[0]
    print(f"groups of {group:5,}: {commits:5,} commits, {total:,} of 4,500 clicks written, {sum(counts.values())} lost")
