# Three groups, and a random draw decides who is the measure. python3 step3.py
import random


def split3(a, lo, hi, pivot):
    """Returns l and r: smaller ones before l, equal ones from l to r, larger ones behind r."""
    l, i, r = lo, lo, hi
    while i <= r:                         # a[i] to a[r] haven't been looked at yet
        if a[i] < pivot:
            a[l], a[i] = a[i], a[l]
            l, i = l + 1, i + 1
        elif pivot < a[i]:
            a[i], a[r] = a[r], a[i]       # who comes from r is new: i stays
            r -= 1
        else:
            i += 1
    return l, r


def quicksort3(a, lo=0, hi=None):
    hi = len(a) - 1 if hi is None else hi
    if lo < hi:
        l, r = split3(a, lo, hi, a[random.randint(lo, hi)])
        quicksort3(a, lo, l - 1)
        quicksort3(a, r + 1, hi)


class Counted:
    """A value that counts how often two of them are compared."""
    looks = 0

    def __init__(self, value):
        self.value = value

    def __lt__(self, other):
        Counted.looks += 1
        return self.value < other.value


def looks(sort, values):
    a = [Counted(v) for v in values]
    Counted.looks = 0
    sort(a)
    assert [c.value for c in a] == sorted(values)
    return Counted.looks


if __name__ == "__main__":
    from step2 import quicksort
    random.seed(36)
    mixed = random.sample(range(400), 400)
    medals = [0] * 220 + [1] * 100 + [2] * 50 + [3] * 20 + [4] * 10
    random.shuffle(medals)
    print("400 children         step 2   step 3")
    for name, line in (("mixed", mixed), ("Monday, in order", range(400)), ("medals, 0 to 4", medals)):
        print(f"{name:18} {looks(quicksort, line):8,} {looks(quicksort3, line):8,}")
