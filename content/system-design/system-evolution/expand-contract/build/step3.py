# Step 3: the same change in six steps, with four versions of the program
import random, sqlite3
from step2 import FIRST, LAST, SERVERS, ROWS, table

READS  = {"A": "name", "B": "name", "C": "rtrim(first_name || ' ' || last_name)", "D": "rtrim(first_name || ' ' || last_name)"}
WRITES = {"A": "name = :text", "D": "first_name = :first, last_name = :last"}
WRITES["B"] = WRITES["C"] = WRITES["A"] + ", " + WRITES["D"]     # B and C write both forms
class Shop:
    def __init__(self):
        self.db, self.servers, self.dice = table(), ["A"] * SERVERS, random.Random(7)
        self.truth = dict(self.db.execute("SELECT id, name FROM customers"))    # what each customer typed last
        self.asked = self.failed = self.wrong = 0

    def turn(self):                                             # a customer changes their name and corrects it at once, then each server reads one
        n = self.dice.randrange(ROWS)
        for version in self.dice.sample(self.servers, 2):       # the two changes reach two different servers
            text = f"Ana {self.dice.randrange(1000)} Silva-{n}"
            first, _, last = text.partition(" ")
            try:
                self.db.execute(f"UPDATE customers SET {WRITES[version]} WHERE id = {n}", dict(text=text, first=first, last=last))
                self.truth[n] = text
            except sqlite3.OperationalError: self.failed += 1
        self.asked += 2 + SERVERS
        for version in self.servers:
            m = self.dice.randrange(ROWS)
            try:
                shown = self.db.execute(f"SELECT {READS[version]} FROM customers WHERE id = {m}").fetchone()[0]
                self.wrong += shown != self.truth[m]
            except sqlite3.OperationalError: self.failed += 1

    def deploy(self, version, until=SERVERS):
        for number in range(until):
            self.turn()
            self.servers[number] = version
        self.turn()

    def expand(self):
        self.db.execute("ALTER TABLE customers ADD COLUMN first_name TEXT")
        self.db.execute("ALTER TABLE customers ADD COLUMN last_name TEXT")

    def backfill(self, rows="first_name IS NULL OR rtrim(first_name || ' ' || last_name) <> name"):
        for start in range(0, ROWS, 10):                        # ten rows at a time, and the shop goes on in between
            self.db.execute(f"UPDATE customers SET first_name = {FIRST}, last_name = {LAST} WHERE id >= {start} AND id < {start + 10} AND ({rows})")
            self.turn()

    def differ(self):                                           # rows whose two forms don't say the same
        return self.db.execute("SELECT count(*) FROM customers WHERE first_name IS NULL OR rtrim(first_name || ' ' || last_name) <> name").fetchone()[0]

    def contract(self):
        self.db.execute("ALTER TABLE customers DROP COLUMN name")
        self.turn()

STEPS = [("1 add two empty columns", lambda s: (s.expand(), s.turn())), ("2 deploy B: writes both", lambda s: s.deploy("B")),
         ("3 fill the old rows", lambda s: s.backfill()), ("4 deploy C: reads the new", lambda s: s.deploy("C")),
         ("5 deploy D: only the new", lambda s: s.deploy("D")), ("6 drop the old column", lambda s: s.contract())]

if __name__ == "__main__":
    shop = Shop()
    print(f"{'step':28}{'requests':>9}{'failed':>8}{'wrong':>7}")
    for name, step in STEPS:
        before = shop.asked, shop.failed, shop.wrong
        step(shop)
        print(f"{name:28}{shop.asked - before[0]:9,}{shop.failed - before[1]:8}{shop.wrong - before[2]:7}")
    assert shop.failed == shop.wrong == 0
    print("columns left:", [row[1] for row in shop.db.execute("PRAGMA table_info(customers)")])
