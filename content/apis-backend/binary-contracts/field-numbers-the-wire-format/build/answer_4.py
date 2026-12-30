# Exercise 4: compare two cards before the new one is printed. Run: python3 answer_4.py
from step2 import ITEM, OLD, SEED

def shape(kind):
    many, one = isinstance(kind, list), kind[0] if isinstance(kind, list) else kind
    return many, one if isinstance(one, str) else "card"

def check(old, new, reserved=()):
    problems = []
    for number, (name, kind) in new.items():
        if number in reserved:
            problems.append(f"line {number} is crossed out and may not come back as {name}")
        elif number in old and old[number][0] != name:
            problems.append(f"line {number} was {old[number][0]} and is now {name}")
        elif number in old and shape(old[number][1]) != shape(kind):
            problems.append(f"line {number}, {name}, changes its type")
        elif number in old and shape(kind)[1] == "card":        # look inside the inner card too
            inner = [k[0] if isinstance(k, list) else k for k in (old[number][1], kind)]
            problems += [f"in {name}: {p}" for p in check(*inner) if p != "fine"]
    for number, (name, kind) in old.items():
        if number not in new and number not in reserved:
            problems.append(f"line {number}, {name}, is gone and not crossed out")
    return problems or ["fine"]

gone = {n: line for n, line in SEED.items() if n != 5}
print(check(SEED, {**SEED, 6: ("deliver_before", "int64")}))
print(check(SEED, {**SEED, 5: ("fertilizer", "int64")}))
print(check(SEED, gone))
print(check(SEED, {**gone, 7: ("fertilizer", "int64")}, reserved={5}))
print(check(gone, {**gone, 5: ("fertilizer", "int64")}, reserved={5}))
print(check(SEED, {**SEED, 4: ("price", "sint64")}))
print(check(OLD, {**OLD, 5: ("items", [{**ITEM, 3: ("discount", "int64")}])}))
