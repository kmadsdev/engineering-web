import itertools
import random
import struct
import sys
import step2
if sys.argv[1:] == ["wrong"]:
    from wrong_way import FromTheLeft as Array
else:
    from step3 import Array

def same(ours, real):
    assert ours.values() == real and ours.length == len(real) <= ours.capacity
    for seat in (-1, len(real), len(real) + 1):          # one before the first, one and two behind the last
        try:
            ours.get(seat)
        except IndexError:
            continue
        raise AssertionError(f"get({seat}) must be refused")

def swap_remove(real, seat):
    value, last = real[seat], real.pop()
    if seat < len(real):
        real[seat] = last
    return value

def play(ours, real, what, seat, value):                 # one operation on both, the same answer or the same refusal
    n = len(real)
    if what == "append":
        ours.append(value), real.append(value)
    elif what == "insert" and 0 <= seat <= n:
        ours.insert(seat, value), real.insert(seat, value)
    elif what == "get" and 0 <= seat < n:
        assert ours.get(seat) == real[seat]
    elif what == "remove" and 0 <= seat < n:
        assert ours.remove(seat) == real.pop(seat)
    elif what == "swap_remove" and 0 <= seat < n:
        assert ours.swap_remove(seat) == swap_remove(real, seat)
    else:
        try:
            getattr(ours, what)(seat, value) if what == "insert" else getattr(ours, what)(seat)
        except IndexError:
            return True
        raise AssertionError(f"{what}({seat}) of {n} must be refused")

def fresh():
    step2.free_blocks.clear()
    step2.next_free = 256
    return Array(), []

SEATS = {"first": lambda n: 0, "middle": lambda n: n // 2, "last": lambda n: n - 1, "behind": lambda n: n}
MOVES = [("append", "first"), ("insert", "first"), ("insert", "middle"), ("insert", "behind"),
         ("remove", "first"), ("remove", "last"), ("get", "last"), ("get", "behind")]

rows = refused = 0
for length in range(1, 7):                               # short rows first
    for row in itertools.product(MOVES, repeat=length):
        rows += 1
        ours, real = fresh()
        for step, (what, where) in enumerate(row):
            seat = SEATS[where]
            no = play(ours, real, what, seat(len(real)), step)
        refused += bool(no)
        if ours.values() != real:
            print(" - ".join(" ".join(move) for move in row))
            print(f"ours {ours.values()}, Python's list {real}")
            sys.exit(0 if sys.argv[1:] else 1)           # with "wrong" we wanted to see this
        same(ours, real)

assert rows == 8 + 8**2 + 8**3 + 8**4 + 8**5 + 8**6
print(f"{rows:,} rows of 1 to 6 operations agree with Python's list, {refused:,} of them end with a refusal")

dice = random.Random(7)
longest = 0
for game in range(1000):
    ours, real = fresh()
    for step in range(100):
        what = dice.choice(["append", "append", "insert", "insert", "remove", "swap_remove", "get"])
        play(ours, real, what, dice.randint(-1, len(real) + 1), dice.randint(-2**63, 2**63 - 1))
        longest = max(longest, len(real))
    same(ours, real)
print(f"1,000 random games of 100 operations agree, the longest array had {longest} elements")

ours, real = fresh()
for value in (2**63, -2**63 - 1, "Ana", None, 1.5):       # nothing that fits into 8 bytes as a whole number
    for add in (ours.append, lambda v: ours.insert(0, v)):
        try:
            add(value)
        except struct.error:
            same(ours, real)
            continue
        raise AssertionError(f"{value!r} must be refused")
    ours.append(5), real.append(5)
print("values that don't fit are refused, and the array stays as it was")
