"""Exercise 2: a repeated key is fine if the amounts are the same. Run: python3 ex2.py"""
import step1, step2, step5


class Ledger(step5.Ledger):
    def post(self, day, what, key=None, **sides):
        with self.all_or_nothing():
            old = self.db.execute("SELECT id FROM txn WHERE key = ?", (key,)).fetchone()
            if old is None:
                return super().post(day, what, key, **sides)
            before = dict(self.db.execute("SELECT envelope, amount FROM entry WHERE txn_id = ?", old))
            if before != sides:
                raise ValueError(f"{key} exists with other amounts: {before}")
            return old[0]                                          # done already, nothing to write


camp = Ledger()
step1.monday(camp)
print("line", camp.post("Tue", "Emil: bread", "receipt-7", food=-15, spent=15))
print("line", camp.post("Tue", "Emil: bread", "receipt-7", food=-15, spent=15))
step2.attempt(camp.post, "Tue", "Emil: bread", "receipt-7", food=-51, spent=51)
camp.show()
