# Exercise 2: a program in the middle reads a status and writes it back.
from step3 import read

def careless(number):
    status, _ = read(number)
    return status.value if status else 0        # unknown becomes 0

def careful(number):
    status, raw = read(number)
    return raw                                  # what came in goes out

for relay in (careless, careful):
    print(f"{relay.__name__:8} 2 -> {relay(2)}   6 -> {relay(6)}")
assert (careless(6), careful(6), careful(2)) == (0, 6, 2)
