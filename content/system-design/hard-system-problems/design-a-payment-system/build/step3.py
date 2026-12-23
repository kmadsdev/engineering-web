# Step 3: ask what became of the slip. "Never seen" is not a no: the boat may still be on the water.
import sys
from bank import Bank
from step1 import twice
from step2 import open_book, note, charge

def settle(db, bank, number, cents, careful=True):
    answer = bank.ask(number)
    if answer == "never seen": answer = bank.cancel(number, cents) if careful else "no"
    note(db, number, answer)
    return answer

if __name__ == "__main__":
    db, bank, careful = open_book(), Bank(), "trusting" not in sys.argv
    seen = {"yes": 0, "no": 0, "canceled": 0}
    for order in range(10_000):
        if charge(db, bank, f"{order}-1", 4290) != "unknown": continue
        answer = settle(db, bank, f"{order}-1", 4290, careful)
        seen[answer] += 1
        if answer == "canceled" or not careful and answer == "no":
            if charge(db, bank, f"{order}-2", 4290) == "unknown": settle(db, bank, f"{order}-2", 4290)
    bank.land()                                                 # now the late boats arrive
    print("answers to the question:", seen)
    print(f"paid twice: {twice(bank)}, still unknown:",
          db.execute("SELECT COUNT(*) FROM slip WHERE state = 'unknown'").fetchone()[0])
