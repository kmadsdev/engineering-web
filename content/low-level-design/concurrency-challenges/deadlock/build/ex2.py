# Exercise 2: the smallest pool that can't wait for itself. Run: python3 ex2.py
from itertools import product

def can_stick(threads, need, pool):          # every way to hand out connections: does one leave nobody able to go on?
    for hand in product(range(need), repeat=threads):          # nobody has all they need yet
        if sum(hand) == pool and any(hand): return True        # none left, and everybody still wants one
    return False

for threads in range(1, 9):
    for need in range(2, 5):
        smallest = next(size for size in range(need, 99) if not can_stick(threads, need, size))
        assert smallest == threads * (need - 1) + 1
print("smallest safe pool = threads x (need - 1) + 1, for 1 to 8 threads that need 2 to 4 connections")
print("8 threads that need 2:", next(size for size in range(2, 99) if not can_stick(8, 2, size)))
