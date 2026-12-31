# A sorted list is a strip too. Four questions, one function.
from step1 import first_yes

def lower(a, x):                       # first position with a value of at least x
    return first_yes(-1, len(a), lambda i: a[i] >= x)

def upper(a, x):                       # first position with a value above x
    return first_yes(-1, len(a), lambda i: a[i] > x)

def contains(a, x):
    i = lower(a, x)
    return i < len(a) and a[i] == x    # first ask whether there is a position at all

def first(a, x):
    return lower(a, x) if contains(a, x) else None

def last(a, x):
    return upper(a, x) - 1 if contains(a, x) else None

def count(a, x):
    return upper(a, x) - lower(a, x)


if __name__ == "__main__":
    doors = [2, 5, 8, 8, 8, 12]
    print("list", doors)
    print("  x  contains  first  last  count  insert at")
    for x in (8, 9, 1, 99):
        print(f"{x:3}  {contains(doors, x)!s:8}  {first(doors, x)!s:5}  {last(doors, x)!s:4}  "
              f"{count(doors, x):5}  {lower(doors, x):9}")
