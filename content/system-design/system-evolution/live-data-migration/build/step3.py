# Step 3: the program dies between two writes. First with dual writes, then with a log
import os, sqlite3, subprocess, sys, tempfile
from step1 import PUT, row, differ
from step2 import GUARD

def dies(point):                                             # killed here, without a goodbye
    if len(sys.argv) > 3 and sys.argv[3] == point:
        os._exit(9)

def open_store(path):
    db = sqlite3.connect(path, isolation_level=None)
    db.executescript("""CREATE TABLE IF NOT EXISTS orders (id INTEGER PRIMARY KEY, status TEXT, version INTEGER);
        CREATE TABLE IF NOT EXISTS log (pos INTEGER PRIMARY KEY, id INTEGER, status TEXT, version INTEGER);
        CREATE TABLE IF NOT EXISTS mark (pos INTEGER);""")
    return db

def write(db, id, status):                                   # row and log record: one commit
    db.execute("BEGIN IMMEDIATE")
    db.execute("UPDATE orders SET status = ?, version = version + 1 WHERE id = ?", (status, id))
    dies("before the commit")
    db.execute("INSERT INTO log (id, status, version) SELECT * FROM orders WHERE id = ?", (id,))
    db.execute("COMMIT")

def follow(source, target, limit=-1):                        # carry the slips over, in order
    done = target.execute("SELECT coalesce(max(pos), 0) FROM mark").fetchone()[0]
    for pos, *r in source.execute("SELECT * FROM log WHERE pos > ? ORDER BY pos LIMIT ?", (done, limit)).fetchall():
        target.execute(GUARD, r)
        dies("before the bookmark")
        target.execute("INSERT INTO mark VALUES (?)", (pos,))

def work(way, folder):
    old, new = (open_store(f"{folder}/{name}.db") for name in ("old", "new"))
    if way == "dual":
        old.execute("UPDATE orders SET status = 'delivered', version = 4 WHERE id = 413")
        dies("after the commit")
        new.execute(PUT, row(old, 413))
    else:
        write(old, 413, "delivered")
        dies("after the commit")
        follow(old, new)

if __name__ == "__main__" and len(sys.argv) > 2:
    work(sys.argv[2], sys.argv[1])
elif __name__ == "__main__":
    for way, point in [("dual", "after the commit"), ("log", "before the commit"),
                       ("log", "after the commit"), ("log", "before the bookmark")]:
        with tempfile.TemporaryDirectory() as folder:
            old, new = (open_store(f"{folder}/{name}.db") for name in ("old", "new"))
            for db in (old, new):
                db.executemany("INSERT INTO orders VALUES (?, 'shipped', 3)", [(i,) for i in range(1, 1001)])
            code = subprocess.run([sys.executable, __file__, folder, way, point]).returncode
            dead = len(differ(old, new))
            if way == "log":
                follow(old, new)                             # the follower starts again at its bookmark
            print(f"{way:4} killed {point:19} (exit {code})  differ: {dead}, after a restart: {len(differ(old, new))}"
                  f"   old {row(old, 413)[1]}, new {row(new, 413)[1]}")
            old.close(), new.close()
