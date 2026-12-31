# Exercise 1: the same rule with "remainder of 30" and times 31. Run: python3 ex1.py
from guests import GUESTS
from seats import TABLES, add_up, numbers

def times31(name):                      # what a programmer would write first
    h = 0
    for n in numbers(name):
        h = h * 31 + n
    return h % TABLES

same = sum(times31(name) == add_up(name) for name in GUESTS)
print(f"{same} of {len(GUESTS)} guests get the table of the adding rule")
print("31 % 30 =", 31 % 30, "  with 32 tables:", 31 % 32)
