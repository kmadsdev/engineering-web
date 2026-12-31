# Exercise 2: "return a > b" as a comparison. True counts as 1, False as 0, and below 0 never comes.
from functools import cmp_to_key
from step3 import check

def lazy(a, b):
    return a > b

print(check(lazy, [9, 14, 22]))
print(sorted([14, 9, 22, 17, 11], key=cmp_to_key(lazy)))
