# Wanted: the first three bookings of a name with L. How many of 2,800 does each way touch?
# Run: python3 lazy.py
from itertools import islice

NAMES = ("Ada Anouk Basti Bela Cosmin Dunja Emil Fenna Gusti Hedda Ilja Jakob Kalle Liv "
         "Mirja Nuri Olga Piet Quinn Rosa Selma Tarek Ulla Valentin Wanda Xaver Yara Zeno").split()
touched = 0


def bookings():
    global touched
    for name in NAMES:
        for school_class in range(1, 101):
            touched += 1
            yield f"{name} {school_class}"


found = [b for b in list(bookings()) if b.startswith("L")][:3]
print("whole lists:", found, "touched:", touched)
touched = 0
found = list(islice((b for b in bookings() if b.startswith("L")), 3))
print("one by one: ", found, "touched:", touched)
assert touched == 13 * 100 + 3
