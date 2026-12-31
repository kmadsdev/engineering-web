# Exercise 4: a card goes into a file and comes back through the front door.
import json
from step3 import Account

def save(account):
    return json.dumps({"version": 1, "number": account._number, "cents": account.balance, "currency": account._currency})

def load(text):
    data = json.loads(text)
    if data["version"] != 1:
        raise ValueError("unknown version")
    return Account(data["number"], data["cents"], data["currency"])     # the constructor checks

ana = Account(1001, 7000)
text = save(ana)
print(text)
back = load(text)
print("same balance:", back.balance == ana.balance, "| same object:", back is ana)
try:
    load(text.replace("7000", "-2000"))
except ValueError as error:
    print("changed file:", error)
