# Step 3: a check of the promise. It tries every value, every pair and every three.
import random
from itertools import product
from step1 import ENTRIES, oksana
from step2 import quirin

def check(compare, values):
    """compare(a, b) is below 0 if a comes first, 0 if they're equal, above 0 if b comes first."""
    values = list(values)                   # all of them are needed several times
    sign = lambda a, b: (compare(a, b) > 0) - (compare(a, b) < 0)
    for a in values:
        if sign(a, a) != 0:
            return f"{a} isn't equal to itself"
    for a, b in product(values, repeat=2):
        if sign(a, b) != -sign(b, a):
            return f"{a} and {b}: the answer depends on who is asked about first"
    for a, b, c in product(values, repeat=3):
        if sign(a, b) < 0 and sign(b, c) < 0 and sign(a, c) >= 0:
            return f"circle: {a} before {b}, {b} before {c}, but not {a} before {c}"
        if sign(a, b) == 0 and sign(b, c) == 0 and sign(a, c) != 0:
            return f"{a} equals {b}, {b} equals {c}, but {a} doesn't equal {c}"
    return "keeps the promise"

def wins(better):                           # turns "is a better?" into below 0, 0, above 0
    return lambda a, b: 1 if better(b, a) else -better(a, b)

def minus(a, b):                            # a - b in 32 bits, as in C and Java
    return (a - b + 2**31) % 2**32 - 2**31

def close(a, b):                            # "equal if closer than 0.1"
    return 0 if abs(a - b) < 0.1 else a - b

coin = random.Random(53)                    # a judge who tosses a coin

if __name__ == "__main__":
    by_name = {t.name: t for t in ENTRIES}
    judge = lambda better: lambda a, b: wins(better)(by_name[a], by_name[b])
    color_first = lambda a, b: (a.color, a.shape, a.stem) > (b.color, b.shape, b.stem)
    tests = [("Oksana", judge(oksana), "ABCDE"), ("Quirin", judge(quirin), "ABCDE"),
             ("color first", judge(color_first), "ABCDE"),
             ("at least as heavy", judge(lambda a, b: a.kg >= b.kg), "ABCDE"),
             ("a - b, small", minus, [-7, 0, 14, 22]),
             ("a - b, large", minus, [-2_000_000_000, 0, 2_000_000_000]),
             ("closer than 0.1", close, [0.0, 0.08, 0.16]),
             ("coin", lambda a, b: coin.choice([-1, 1]), "ABCDE")]
    for name, compare, values in tests:
        print(f"{name:17} {check(compare, values)}")
