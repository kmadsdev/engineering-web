# Exercise 2: the last value that is at most x.
from step1 import first_yes

def at_most(a, x):
    i = first_yes(-1, len(a), lambda i: a[i] > x) - 1    # one before the first that's too large
    return a[i] if i >= 0 else None

doors = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
print({x: at_most(doors, x) for x in (1, 2, 24, 99)})
for x in range(100):
    assert at_most(doors, x) == max((v for v in doors if v <= x), default=None)
