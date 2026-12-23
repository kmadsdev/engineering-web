"""Deletes that follow the log: 1,000 price changes, and a follower that dies in the middle."""
import sqlite3, sys

def shop():
    db = sqlite3.connect(":memory:")
    db.executescript("""
        CREATE TABLE product (id INTEGER PRIMARY KEY, price INTEGER);
        CREATE TABLE log (position INTEGER PRIMARY KEY, id INTEGER);
        CREATE TABLE follower (position INTEGER);
        INSERT INTO follower VALUES (0);
        CREATE TRIGGER note AFTER UPDATE OF price ON product
            BEGIN INSERT INTO log (id) VALUES (new.id); END;""")
    db.executemany("INSERT INTO product VALUES (?, 59)", [(i,) for i in range(1, 1001)])
    db.commit()
    return db, {i: 59 for i in range(1, 1001)}

def follow(db, cache, die_after=None, batch=100):
    """Delete, then save the position. Whoever dies in between does the batch once more."""
    done = 0
    while True:
        at = db.execute("SELECT position FROM follower").fetchone()[0]
        rows = db.execute("SELECT position, id FROM log WHERE position > ? ORDER BY position LIMIT ?", (at, batch)).fetchall()
        if not rows: return done
        for position, id in rows:
            cache.pop(id, None)
            done += 1
            if done == die_after: return done
        db.execute("UPDATE follower SET position = ?", (rows[-1][0],))
        db.commit()

def wrong(db, cache):
    return sum(cache.get(id, price) != price for id, price in db.execute("SELECT * FROM product"))

if __name__ == "__main__":
    db, cache = shop()
    for id in range(1, 901):                                              # the shop's own program
        db.execute("UPDATE product SET price = 49 WHERE id = ?", (id,)); db.commit()
        if id % 1000 != 500: cache.pop(id, None)                          # its delete no. 500 is lost
    db.execute("UPDATE product SET price = 49 WHERE id > 900"); db.commit()   # somebody types SQL by hand
    print("the program deletes:       ", wrong(db, cache), "wrong copies")
    db2, cache = shop()
    db.backup(db2)
    first = follow(db2, cache, die_after=250)
    print("the follower dies after:   ", first, "deletes, position", db2.execute("SELECT position FROM follower").fetchone()[0], "is saved,", wrong(db2, cache), "still wrong")
    second = follow(db2, cache)
    print("the next follower does:    ", second, "deletes,", first + second - 1000, "of them a second time,", wrong(db2, cache), "wrong copies")
