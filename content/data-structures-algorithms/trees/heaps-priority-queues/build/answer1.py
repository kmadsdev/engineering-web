# Exercise 1. Run: python3 answer1.py
from step2 import broken_at

for row in ([1, 3, 2, 7, 4, 2, 9], [1, 3, 2, 7, 4, 1, 9], [5, 5, 5, 5], [9, 8, 7], [], [4]):
    print(row, "breaks at", broken_at(row))
