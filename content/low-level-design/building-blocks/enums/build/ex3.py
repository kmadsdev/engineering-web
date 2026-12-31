# Exercise 3: Ansel's rule turned around. It names what is allowed, and everything else is not.
from step1 import NAMES, ansel

def ansel_safe(number):
    if NAMES.get(number) == "PAID":
        return "HAND OUT the board"
    return "wait" if NAMES.get(number) == "CREATED" else "keep the board"

for number in range(0, 8):
    if ansel(number) != ansel_safe(number):
        print(number, NAMES.get(number, "?"), "|", ansel(number), "|", ansel_safe(number))
assert all(ansel(n) == ansel_safe(n) for n in NAMES)            # the same for each status on the list
assert [n for n in range(8) if ansel(n) != ansel_safe(n)] == [0, 6, 7]
