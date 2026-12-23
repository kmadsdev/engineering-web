# Answers to the exercises: python3 answers.py 1, 2, 3 or 4
import sys
from bank import Bank, Silence
from step1 import charge, twice
from step4 import Shop, finish, open_books, recover, take_back

def one():
    bank, orders = Bank(), 100_000
    for order in range(orders): charge(bank, order, 4290)
    bank.land()
    print(f"by hand {orders * 0.01 * 0.7 * 0.9 * 0.9:.0f}, counted {twice(bank)}, for 10 M a day and 1 in 1,000: {10_000_000 * 0.001 * 0.567:,.0f}")
if sys.argv[1] == "1": one()

def two():
    for known in ("never arrived", "paid, answer lost", "paid, we know it"):
        db, bank, shop = open_books(), Bank(silent=0), Shop()
        with db: db.execute("INSERT INTO slip (number, cents, state) VALUES ('88-1', 4290, 'sent')")
        if known != "never arrived": bank.receive("88-1", 4290)
        if known == "paid, we know it": finish(db, "88-1", 4290, "yes")
        take_back(db, bank, shop, "88-1")
        late = bank.receive("88-1", 4290)               # and here slip 88 lands (again)
        entries = [c for c, in db.execute("SELECT cents FROM entry WHERE account = 'bank owes us'")]
        print(f"{known:18} bank {sum(c for _, c in bank.file)}, our entries {entries}, a late slip: {late}")
if sys.argv[1] == "2": two()

def three():
    class Deaf(Bank):                                   # does what it's told, but its first two answers are lost
        lost = 2
        def cancel(self, number, cents):
            answer = super().cancel(number, cents)
            if self.lost: self.lost -= 1; raise Silence
            return answer
    bank, tries, answer = Deaf(silent=0), 0, None
    bank.receive("88-1", 4290)
    while answer is None:
        tries += 1
        try: answer = bank.cancel("88-1", 4290)
        except Silence: pass                            # the same number again, a bit later
    print(f"{answer} after {tries} tries, bank's list: {bank.file}")
if sys.argv[1] == "3": three()

def four():
    db, bank, shop = open_books(), Bank(silent=0), Shop()
    with db: db.execute("INSERT INTO slip (number, cents, state) VALUES ('88-1', 4290, 'unknown')")
    bank.receive("88-1", 4290)
    for worker in "AB": finish(db, "88-1", 4290, bank.ask("88-1"))      # both have asked, both write
    recover(db, bank, shop)
    print(db.execute("SELECT COUNT(*) FROM entry").fetchone()[0], "entries, the shop heard it", shop.heard, "time")
if sys.argv[1] == "4": four()
