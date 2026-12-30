"""Step 3: a mistake gets an opposite line, and every balance can be explained. Run: python3 step3.py"""
import step1, step2


class Ledger(step2.Ledger):
    def reverse(self, number, day):
        sides = dict(self.db.execute("SELECT envelope, -amount FROM entry WHERE txn_id = ?", (number,)))
        return self.post(day, f"opposite of line {number}", f"reverse-{number}", **sides)

    def statement(self, envelope):
        total = 0
        for number, day, what, amount in self.db.execute(
                "SELECT id, day, what, amount FROM entry JOIN txn ON id = txn_id WHERE envelope = ? ORDER BY id", (envelope,)):
            total += amount
            print(f"{number:>3} {day}  {what:<30}{amount:>5}{total:>6}")


def tuesday(camp):
    wrong = camp.post("Tue", "Emil: bread and milk", food=-56, spent=56)   # the receipt says 65
    camp.reverse(wrong, "Tue")
    camp.post("Tue", "Emil: bread and milk, 65", food=-65, spent=65)
    return wrong


if __name__ == "__main__":
    camp = Ledger()
    step1.monday(camp)
    wrong = tuesday(camp)
    camp.statement("food")
    camp.show()
    step2.attempt(camp.reverse, wrong, "Tue")                      # a second person repairs it too
