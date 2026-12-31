# Exercise 1: one teller with 2 steps, one with 3. Run: python3 ex1.py
from itertools import combinations
places = list(combinations(range(5), 2))     # at which two of the five moments does Yannis act?
for p in places: print("".join("Y" if i in p else "A" for i in range(5)), end=" ")
print("\n", len(places), " orders, 5! / (2! x 3!) = ", 120 // (2 * 6), sep="")
