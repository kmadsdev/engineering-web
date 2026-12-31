"""Three ways to break the strip. Run: python3 break.py stranger | short | twice"""
import sys
from step1 import FLATS, KEYS
from step2 import row, strip

def stranger():                                            # flat 8 is new and appears in no pair
    n = max(max(pair) for pair in KEYS) + 1
    print("flats counted from the pairs:", n)
    try:
        print(row(strip(n, KEYS), 8))
    except IndexError as error:
        print("flat 8 has the keys of ... IndexError:", error)
    print("with the true number, 9:", row(strip(9, KEYS), 8))

def short():                                               # n offsets instead of n + 1, in one piece of memory
    offsets, targets = strip(FLATS, KEYS)
    for behind in (12, 0):                             # what happens to lie behind the short list
        memory = list(offsets[:FLATS]) + [behind]
        answers = [list(targets[memory[u]:memory[u + 1]]) for u in range(FLATS)]
        wrong = [u for u in range(FLATS) if answers[u] != row((offsets, targets), u)]
        print(f"behind the list lies {behind:>2}: flat 7 has the keys of {answers[7]}, wrong rows: {wrong}")

def twice():                                               # one key was written down twice
    house = strip(FLATS, KEYS + [(7, 2)])
    print("flat 7 has the keys of", row(house, 7), "and", house[0][8] - house[0][7], "keys")

DEMOS = {"stranger": stranger, "short": short, "twice": twice}
if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in DEMOS:
        sys.exit(__doc__)
    DEMOS[sys.argv[1]]()
