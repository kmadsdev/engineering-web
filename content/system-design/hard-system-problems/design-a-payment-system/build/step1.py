# Step 1: no answer? Write a new slip and send the next boat.
from collections import Counter
from bank import Bank, Silence

def charge(bank, order, cents):
    for attempt in (1, 2, 3):
        try: return bank.pay(f"{order}-{attempt}", cents)       # a new number each time
        except Silence: pass
    return "no"

def twice(bank):                                                # orders that the bank has paid more than once
    paid = Counter()
    for number, cents in bank.file: paid[number.split("-")[0]] += cents // abs(cents)
    return sum(n > 1 for n in paid.values())

if __name__ == "__main__":
    bank = Bank()
    for order in range(10_000): charge(bank, order, 4290)
    bank.land()
    print("10,000 orders of 42.90")
    print(f"paid twice: {twice(bank)}, too much: {twice(bank) * 42.90:,.2f} EUR")
