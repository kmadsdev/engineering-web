# Break it: note the slip after the call instead of before it, and let the program die now and then.
import random, sys
from bank import Bank
from step4 import Crash, Shop, open_books, recover, finish

def pay(db, bank, number, cents, late_note, dies):
    note = lambda: db.execute("INSERT INTO slip (number, cents, state) VALUES (?, ?, 'sent')", (number, cents))
    if not late_note: note(); db.commit()
    answer = bank.pay(number, cents)
    if dies: raise Crash                                        # the bank has answered, and nobody writes it down
    if late_note: note()
    finish(db, number, cents, answer)

for late_note in (True, False):
    db, bank, shop, dice = open_books(), Bank(silent=0), Shop(), random.Random(7)
    for order in range(10_000):
        try: pay(db, bank, f"{order}-1", 4290, late_note, dies=dice.random() < 0.001)
        except Crash: recover(db, bank, shop)                   # the program starts again and looks into its book
    known = {n for n, in db.execute("SELECT number FROM slip WHERE state = 'yes'")}
    lost = [c for n, c in bank.file if n not in known]
    print("note after the call: " if late_note else "note before the call:",
          f"{len(lost)} payments without a line, {sum(lost) / 100:,.2f} EUR nobody knows about")
