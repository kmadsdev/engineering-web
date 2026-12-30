"""Step 5: the evening check, and a close that finds the day of a forged row. Run: python3 step5.py"""
import step1, step3, step4


class Ledger(step4.Ledger):
    def __init__(self):
        super().__init__()
        self.db.execute("CREATE TABLE closed (day TEXT, envelope TEXT, change INTEGER)")

    def day(self, day):
        return dict(self.db.execute("""SELECT envelope, sum(amount) FROM entry JOIN txn ON id = txn_id
                                       WHERE day = ? GROUP BY envelope""", (day,)))

    def close(self, day):                                          # written once, best kept in another place
        self.db.executemany("INSERT INTO closed VALUES (?, ?, ?)", [(day, e, a) for e, a in self.day(day).items()])

    def check(self):
        found = [f"line {n} is off by {s}" for n, s in self.db.execute(
            "SELECT txn_id, sum(amount) FROM entry GROUP BY txn_id HAVING sum(amount) <> 0")]
        for day, in self.db.execute("SELECT DISTINCT day FROM closed").fetchall():
            then, now = dict(self.db.execute("SELECT envelope, change FROM closed WHERE day = ?", (day,))), self.day(day)
            found += [f"{day}, {e}: closed with {then.get(e, 0)}, now {now.get(e, 0)}"
                      for e in sorted({*then, *now}) if then.get(e, 0) != now.get(e, 0)]
        print("\n".join(found) or "nothing found")


def two_days():
    camp = Ledger()
    step1.monday(camp); camp.close("Mon")
    step3.tuesday(camp); camp.close("Tue")
    return camp


if __name__ == "__main__":
    camp = two_days()
    camp.check()
    camp.db.execute("DROP TRIGGER no_update")                      # somebody with all rights
    print("-- one row of line 4 is changed by hand")
    camp.db.execute("UPDATE entry SET amount = -40 WHERE txn_id = 4 AND envelope = 'food'")
    camp.check()
    print("-- the other row as well, so that line 4 adds up again")
    camp.db.execute("UPDATE entry SET amount = 40 WHERE txn_id = 4 AND envelope = 'spent'")
    camp.check()
    print("-- lines 5 and 7 of a new list, both sides, changes that cancel on Tuesday")
    camp = two_days()
    camp.db.execute("DROP TRIGGER no_update")
    for line, amount in ((5, 16), (7, 105)):                       # were 56 and 65
        camp.db.execute("UPDATE entry SET amount = amount / abs(amount) * ? WHERE txn_id = ?", (amount, line))
    camp.check()
