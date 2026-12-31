# The same on one field: children only change places. python3 step2.py
from step1 import heights


def split(a, lo, hi, tell=None):
    """a[lo] moves to its final place. Nothing larger is left of it, nothing smaller right."""
    pivot, i, j = a[lo], lo, hi + 1
    while True:
        i += 1
        while i < hi and a[i] < pivot:    # the left helper looks for one who has to go right
            i += 1
        j -= 1
        while pivot < a[j]:               # the right helper looks for one who has to go left
            j -= 1
        if i >= j:                        # they have met
            break
        a[i], a[j] = a[j], a[i]
        if tell:
            tell(a, i, j)
    a[lo], a[j] = a[j], a[lo]
    if tell:
        tell(a, lo, j)
    return j


def quicksort(a, lo=0, hi=None):
    hi = len(a) - 1 if hi is None else hi
    if lo < hi:
        m = split(a, lo, hi)
        quicksort(a, lo, m - 1)
        quicksort(a, m + 1, hi)


if __name__ == "__main__":
    field = heights[:]
    print("start    ", field)
    place = split(field, 0, 7, lambda a, i, j: print(f"{i} and {j}  ", a))
    print("146 stands at place", place, "for good")
    quicksort(field)
    print("sorted   ", field)
