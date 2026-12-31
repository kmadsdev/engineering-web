# Step 4: 100,000 cards. What does one weigh?
import sys, tracemalloc
from step2 import Account

class Slim:                            # __slots__: these boxes and no others
    __slots__ = ("number", "balance", "currency", "open")
    __init__ = Account.__init__
    withdraw = Account.withdraw

def as_dict(number, balance):
    return {"number": number, "balance": balance, "currency": "EUR", "open": True}

def bytes_each(make, n=100_000):
    numbers = list(range(1000, 1000 + n))      # exist before, so they aren't counted
    cards = [None] * n
    tracemalloc.start()
    for i in range(n):
        cards[i] = make(numbers[i], 10000)
    size = tracemalloc.get_traced_memory()[0] / n
    tracemalloc.stop()
    return size

print("Python", sys.version.split()[0])
for name, make in ("dictionary", as_dict), ("class", Account), ("class with __slots__", Slim):
    print(f"{name:22}{bytes_each(make):5.0f} bytes per card, without its numbers")
try:
    Slim(1002, 3000).balence = 1
except AttributeError as error:
    print("balence:", error)
