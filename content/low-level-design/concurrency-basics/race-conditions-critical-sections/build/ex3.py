# Exercise 3: a teller who gets a "no" goes away and forgets to hang up. Run: python3 ex3.py
from step1 import Bank
from step3 import explore, honest
from step4 import free

def forgets(bank, me):
    yield "gets the line", free(bank)
    bank.line = me
    yield "asks how much there is"
    if bank.card < 80: return                # the way out that nobody tested
    seen = bank.card
    yield "says: now it has 20"
    bank.card = seen - 80; bank.till[me] = 80
    yield "hangs up"
    bank.line = None

def three_tills():
    bank = Bank(); bank.till = [0, 0, 0]
    return bank

for n in (2, 3):
    found = explore([forgets] * n, three_tills, honest)
    print(f"{n} tellers: {found['orders']} orders, {len(found['bad'])} bad, {len(found['stuck'])} stuck")
print("\n".join(found["stuck"][0]))
