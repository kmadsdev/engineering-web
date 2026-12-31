# Step 2: sum and place in one row, saved in one transaction after every hundredth coin.
import os, sqlite3, sys, tempfile
from step1 import coins, money

def open_book(path):
    db = sqlite3.connect(path, isolation_level=None)             # we say BEGIN and COMMIT ourselves
    db.execute("CREATE TABLE IF NOT EXISTS book (id INTEGER PRIMARY KEY, place INTEGER, total INTEGER)")
    db.execute("INSERT OR IGNORE INTO book VALUES (1, 0, 0)")
    return db

def count(db, every=100, crash=None):
    place, total = db.execute("SELECT place, total FROM book").fetchone()    # first of all: where was I?
    began = place
    while place < len(coins):
        for coin in coins[place:place + every]:
            total += coin
            place += 1
            if place == crash:
                db.close()                                       # total and place in memory are gone
                return began, place
        db.execute("BEGIN")
        db.execute("UPDATE book SET place = ?, total = ?", (place, total))
        db.execute("COMMIT")                                     # both numbers, or none
    return began, place

if __name__ == "__main__":
    every, crash = (int(a) for a in sys.argv[1:3]) if len(sys.argv) > 2 else (100, 4310)
    if every < 1 or not 1 <= crash <= len(coins):
        sys.exit("every must be 1 or more, crash a coin between 1 and 10,000")
    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, "book.db")
        count(open_book(path), every, crash)
        db = open_book(path)
        place, total = db.execute("SELECT place, total FROM book").fetchone()
        print(f"crash at coin {crash:,}. The book says: {place:,} coins, {money(total)}")
        count(db, every)
        place, total = db.execute("SELECT place, total FROM book").fetchone()
        print(f"counted again: {crash - (crash - 1) // every * every} coins")
        print(f"at the end {money(total)}, right is {money(sum(coins))}")
        assert total == sum(coins)
