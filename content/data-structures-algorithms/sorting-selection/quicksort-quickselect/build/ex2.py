# Exercise 2: 400 equal values, with one hand, two hands and three groups. python3 ex2.py
from step2 import quicksort
from step3 import looks, quicksort3


def quicksort1(a, lo=0, hi=None):
    hi = len(a) - 1 if hi is None else hi
    if lo < hi:
        pivot, border = a[lo], lo
        for i in range(lo + 1, hi + 1):
            if a[i] < pivot:
                border += 1
                a[border], a[i] = a[i], a[border]
        a[lo], a[border] = a[border], a[lo]
        quicksort1(a, lo, border - 1)
        quicksort1(a, border + 1, hi)


for name, sort in (("one hand", quicksort1), ("two hands", quicksort), ("three groups", quicksort3)):
    print(f"{name:13} {looks(sort, [7] * 400):7,}")
