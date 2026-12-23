# Step 2: a line in the book before the boat leaves, and a third state: unknown.
import sqlite3
from bank import Bank, Silence
from step1 import twice

def open_book():
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE slip (number TEXT PRIMARY KEY, cents INT, state TEXT, unwanted INT DEFAULT 0)")
    return db

def note(db, number, state):
    with db: db.execute("UPDATE slip SET state = ? WHERE number = ?", (state, number))

def charge(db, bank, number, cents):
    with db: db.execute("INSERT INTO slip (number, cents, state) VALUES (?, ?, 'sent')", (number, cents))   # first the book
    try: answer = bank.pay(number, cents)                       # then the boat
    except Silence: answer = "unknown"
    note(db, number, answer)
    return answer

if __name__ == "__main__":
    db, bank = open_book(), Bank()
    for order in range(10_000): charge(db, bank, f"{order}-1", 4290)
    bank.land()
    print("the book:", dict(db.execute("SELECT state, COUNT(*) FROM slip GROUP BY state")))
    unknown = [n for n, in db.execute("SELECT number FROM slip WHERE state = 'unknown'")]
    print(f"paid twice: {twice(bank)}")
    print(f"of {len(unknown)} unknown slips the bank has paid {sum(bank.ask(n) == 'yes' for n in unknown)}")
