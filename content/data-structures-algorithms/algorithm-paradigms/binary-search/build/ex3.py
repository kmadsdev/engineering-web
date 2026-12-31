# Exercise 3: nobody knows where the strip ends.
from step1 import first_yes

def first_yes_without_end(yes):
    lo, hi = -1, 0
    while not yes(hi):                   # 0, 1, 3, 7, 15 ...: the distance doubles
        lo, hi = hi, 2 * hi + 1
    return first_yes(lo, hi, yes)

for answer in (0, 1, 5, 287, 1_000_000):
    looks = []
    assert first_yes_without_end(lambda p: looks.append(p) or p >= answer) == answer
    print(f"answer {answer:9,}: {len(looks):2} looks")
