# One walk that nobody finishes, and what SQLite has to keep for it.
# Run: python3 open_walk.py     (about 40 MB in a temporary folder, removed at the end)
import os
import sqlite3
import tempfile

COMMITS = 6000


def names(db):
    cursor = db.execute("SELECT name FROM booking ORDER BY id")
    try:
        for (name,) in cursor:
            yield name
    finally:
        cursor.close()


def play(half_read):
    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, "trips.db")
        writer = sqlite3.connect(path, isolation_level=None)
        writer.execute("PRAGMA journal_mode = WAL")
        writer.execute("PRAGMA synchronous = OFF")
        writer.execute("PRAGMA wal_autocheckpoint = 1000")
        writer.execute("CREATE TABLE booking (id INTEGER PRIMARY KEY, name TEXT, seat INTEGER)")
        writer.executemany("INSERT INTO booking VALUES (?, ?, 0)", [(i, f"child {i}") for i in range(2800)])
        writer.execute("PRAGMA wal_checkpoint(TRUNCATE)").fetchall()       # both runs begin with an empty log
        reader = sqlite3.connect(path, isolation_level=None)
        walk = names(reader)
        first = next(walk)
        if not half_read:
            walk.close()
        for i in range(COMMITS):
            writer.execute("UPDATE booking SET seat = seat + 1 WHERE id = 7")
        size = os.path.getsize(path + "-wal") / 1e6
        print(f"{'walk left at ' + first if half_read else 'walk closed':24} log: {size:5.1f} MB", end="   ")
        walk.close()
        writer.execute("PRAGMA wal_checkpoint(TRUNCATE)").fetchall()
        print(f"after close() and a checkpoint: {os.path.getsize(path + '-wal') / 1e6:.1f} MB")
        reader.close()
        writer.close()


print(f"{COMMITS:,} small changes beside one walk")
play(half_read=False)
play(half_read=True)
