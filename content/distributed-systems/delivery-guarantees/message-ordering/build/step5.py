# Step 5: a note on the door. Each event carries its number, and the table takes only a higher one.
import sqlite3
from itertools import permutations

EVENTS = [(7001, 1, "created"), (7001, 2, "paid"), (7001, 3, "canceled")]
PLAIN = """INSERT INTO orders VALUES (?, ?, ?)
           ON CONFLICT (id) DO UPDATE SET version = excluded.version, status = excluded.status"""
NEWER = PLAIN + " WHERE excluded.version > orders.version"

def table():
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, version INTEGER NOT NULL, status TEXT NOT NULL)")
    return db

def play(sql, events):
    db = table()
    for event in events:
        db.execute(sql, event)
    return db.execute("SELECT status FROM orders").fetchone()[0]

if __name__ == "__main__":
    print("arrives as    last one wins   higher number wins")
    for events in permutations(EVENTS):
        numbers = " ".join(str(version) for _, version, _ in events)
        print(f"{numbers:<13} {play(PLAIN, events):<15} {play(NEWER, events)}")
        assert play(NEWER, events) == "canceled"
    db = table()                                       # the trap: a clean-up deletes the row of an order that's over
    db.execute(NEWER, EVENTS[2])
    db.execute("DELETE FROM orders WHERE id = 7001")
    db.execute(NEWER, EVENTS[1])                       # version 2 comes late and finds nothing to compare with
    print("3 stored, row deleted, then 2:", db.execute("SELECT status FROM orders").fetchone()[0])
