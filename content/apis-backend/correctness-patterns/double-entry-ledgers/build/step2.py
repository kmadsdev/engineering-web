"""Step 2: refuse what doesn't add up, what came twice, and every change of an old row. Run: python3 step2.py"""
import contextlib, sqlite3
import step1


class Ledger(step1.Ledger):
    def __init__(self):
        super().__init__()
        self.db.executescript("""
            ALTER TABLE txn ADD COLUMN key TEXT;
            CREATE UNIQUE INDEX one_key ON txn (key);
            CREATE TRIGGER no_update BEFORE UPDATE ON entry BEGIN SELECT raise(ABORT, 'entries never change'); END;
            CREATE TRIGGER no_delete BEFORE DELETE ON entry BEGIN SELECT raise(ABORT, 'entries never go'); END;""")

    @contextlib.contextmanager
    def all_or_nothing(self):
        if self.db.in_transaction:                                 # part of a bigger one already
            yield
            return
        with self.db:                                              # commits, or undoes everything after an error
            self.db.execute("BEGIN IMMEDIATE")
            yield

    def post(self, day, what, key=None, **sides):
        if sum(sides.values()) != 0:
            raise ValueError(f"off by {sum(sides.values())}: {what}")
        with self.all_or_nothing():
            number = self.db.execute("INSERT INTO txn (day, what, key) VALUES (?, ?, ?)", (day, what, key)).lastrowid
            self.db.executemany("INSERT INTO entry VALUES (?, ?, ?)", [(number, e, a) for e, a in sides.items()])
        return number


def attempt(action, *args, **sides):
    try:
        action(*args, **sides)
        print("accepted")
    except (ValueError, sqlite3.Error) as error:
        print("refused:", error)


if __name__ == "__main__":
    camp = Ledger()
    step1.monday(camp)
    attempt(camp.post, "Mon", "Lotte in a hurry", food=-20, trips=12)
    attempt(camp.post, "Tue", "Emil: bread", "receipt-7", food=-15, spent=15)
    attempt(camp.post, "Tue", "Emil: bread", "receipt-7", food=-15, spent=15)
    attempt(camp.db.execute, "UPDATE entry SET amount = 1000 WHERE envelope = 'food'")
    camp.show()
