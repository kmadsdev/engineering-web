# Step 4: the answer, the money entries and the message to the shop are saved together, or not at all.
import sys
from bank import Bank, Silence
from step2 import open_book, note

class Crash(Exception): pass
dies = 0                                                        # the place at which the program dies
def at(place):
    if place == dies: raise Crash

class Shop:
    def __init__(self): self.heard, self.knows = 0, {}
    def hear(self, id, number, text):
        self.heard += 1
        self.knows.setdefault(id, (number, text))               # a known id changes nothing

def open_books():
    db = open_book()
    db.executescript("""
      CREATE TABLE entry (number TEXT, kind TEXT, account TEXT, cents INT, UNIQUE (number, kind, account));
      CREATE TABLE message (id INTEGER PRIMARY KEY, number TEXT, text TEXT, sent INT DEFAULT 0)""")
    return db

def finish(db, number, cents, answer):
    fee = round(cents * 0.015) + 25
    with db:                                                    # one commit for all of it
        new = db.execute("UPDATE slip SET state = ?1 WHERE number = ?2 AND (state IN ('sent', 'unknown')"
                         " OR state = 'yes' AND ?1 = 'canceled')", (answer, number))
        if new.rowcount == 0: return                            # somebody has finished it before
        if answer == "yes":
            for account, amount in (("bank owes us", cents), ("we owe the shop", fee - cents), ("our fee", -fee)):
                db.execute("INSERT INTO entry VALUES (?, 'sale', ?, ?)", (number, account, amount))
        if answer == "yes" and db.execute("SELECT unwanted FROM slip WHERE number = ?", (number,)).fetchone()[0]:
            return                                              # booked, but not reported: recover() takes it back
        if answer == "canceled":                                # was it a yes before? Then its entries are mirrored
            db.execute("INSERT INTO entry SELECT number, 'reversal', account, -cents FROM entry WHERE number = ?", (number,))
        db.execute("INSERT INTO message (number, text) VALUES (?, ?)", (number, answer))

def pay(db, bank, shop, number, cents):
    at(1)
    with db: db.execute("INSERT INTO slip (number, cents, state) VALUES (?, ?, 'sent')", (number, cents))
    at(2)
    try: answer = bank.pay(number, cents)
    except Silence:
        note(db, number, "unknown"); at(3)
        return recover(db, bank, shop)
    at(4); finish(db, number, cents, answer); at(5)
    deliver(db, shop)

def deliver(db, shop):
    for id, number, text in db.execute("SELECT id, number, text FROM message WHERE sent = 0").fetchall():
        shop.hear(id, number, text); at(6)
        with db: db.execute("UPDATE message SET sent = 1 WHERE id = ?", (id,))

def take_back(db, bank, shop, number):                          # the buyer has paid in another way
    with db: db.execute("UPDATE slip SET unwanted = 1 WHERE number = ?", (number,))        # first the book, again
    at(9); recover(db, bank, shop)

def recover(db, bank, shop):                                    # runs after a start, and every minute
    for number, cents, unwanted in db.execute("SELECT number, cents, unwanted FROM slip WHERE state IN ('sent', 'unknown')"
                                              " OR state = 'yes' AND unwanted").fetchall():
        answer = "never seen" if unwanted else bank.ask(number); at(7)      # unwanted: no question, just the cancel
        if answer == "never seen": answer = bank.cancel(number, cents); at(8)
        finish(db, number, cents, answer)
    deliver(db, shop)

if __name__ == "__main__":
    db, bank, shop = open_books(), Bank(silent=0), Shop()
    pay(db, bank, shop, "8412907-1", 4290)
    for row in db.execute("SELECT account, cents FROM entry"): print(f"{row[0]:16}{row[1] / 100:8.2f}")
    print("sum", db.execute("SELECT SUM(cents) FROM entry").fetchone()[0], "| the shop knows:", shop.knows)
