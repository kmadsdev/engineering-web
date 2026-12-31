# Exercise 2: two sorted walks become one, and neither list is ever held whole.
# Run: python3 ex2.py
from itertools import count, islice

from ex1 import Peek


def merged(left, right):
    left, right, end = Peek(left), Peek(right), object()
    while (a := left.look(end)) is not end and (b := right.look(end)) is not end:
        yield next(right) if b < a else next(left)
    yield from left
    yield from right


print(*merged(["Ada", "Mirja", "Zeno"], ["Liv", "Mirja"]))
print(*merged([], ["Liv"]), "|", *merged([], []))
print(*islice(merged(count(0, 3), count(0, 5)), 9))
