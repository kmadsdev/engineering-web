"""Step 1: a list with two envelopes per line. Run: python3 step1.py"""
import sqlite3


class Ledger:
    def __init__(self):
        self.db = sqlite3.connect(":memory:", isolation_level=None)
        self.db.executescript("""
            CREATE TABLE txn (id INTEGER PRIMARY KEY, day TEXT, what TEXT);
            CREATE TABLE entry (txn_id INTEGER, envelope TEXT, amount INTEGER);
            CREATE VIEW balance AS SELECT envelope, sum(amount) AS amount FROM entry GROUP BY envelope;""")

    def post(self, day, what, **sides):
        number = self.db.execute("INSERT INTO txn (day, what) VALUES (?, ?)", (day, what)).lastrowid
        self.db.executemany("INSERT INTO entry VALUES (?, ?, ?)", [(number, e, a) for e, a in sides.items()])
        return number

    def show(self):
        rows = self.db.execute("SELECT envelope, amount FROM balance").fetchall()
        print("  ".join(f"{e} {a}" for e, a in rows), "| sum", sum(a for _, a in rows))


def monday(camp):
    camp.post("Mon", "24 families pay for the camp", food=200, trips=150, camp_fees=-350)
    camp.post("Mon", "24 deposits of 20", deposits=480, owed_to_parents=-480)
    camp.post("Mon", "Lotte: 20 more for the ferry", food=-20, trips=20)
    camp.post("Mon", "Emil: vegetables", food=-60, spent=60)


if __name__ == "__main__":
    camp = Ledger()
    monday(camp)
    camp.show()
    camp.post("Mon", "Lotte in a hurry", food=-20, trips=12)       # nobody stops her yet
    camp.show()
