# Doug McIlroy's opponent: it invents the values while the sort asks. python3 opponent.py
import random
import sys
from step2 import quicksort
from step3 import quicksort3, split3
from step4 import introsort, heapsort


class Opponent:
    """Every value is open ("gas") until a comparison forces it, and then it gets the smallest number left."""

    def __init__(self, n):
        self.value = [None] * n
        self.fixed = self.questions = 0
        self.suspect = None               # the open one that was asked about last: likely the pivot

    def less(self, x, y):
        self.questions += 1
        v = self.value
        if v[x] is None and v[y] is None:
            z = x if x == self.suspect else y
            v[z] = self.fixed
            self.fixed += 1
        if v[x] is None:
            self.suspect = x
            return False                  # an open value counts as larger than all fixed ones
        if v[y] is None:
            self.suspect = y
            return True
        return v[x] < v[y]


class Ghost:
    def __init__(self, number, opponent):
        self.number, self.opponent = number, opponent

    def __lt__(self, other):
        return self.opponent.less(self.number, other.number)


def attack(sort, n):
    """The number of questions, and an ordinary list of numbers that causes them again."""
    foe = Opponent(n)
    ghosts = [Ghost(i, foe) for i in range(n)]
    sort(ghosts)
    last = foe.fixed
    return foe.questions, [last if v is None else v for v in foe.value]


def middle(a, x, y, z):
    """The place of the middle one of three values."""
    if a[y] < a[x]:
        x, y = y, x
    if a[z] < a[y]:
        y = x if a[z] < a[x] else z
    return y


def quicksort_mid3(a, lo=0, hi=None):
    """Quicksort with the middle of three as its measure, and without insurance."""
    hi = len(a) - 1 if hi is None else hi
    if lo < hi:
        l, r = split3(a, lo, hi, a[middle(a, lo, (lo + hi) // 2, hi)])
        quicksort_mid3(a, lo, l - 1)
        quicksort_mid3(a, r + 1, hi)


WAYS = [("first one", quicksort), ("random one", quicksort3), ("middle of three", quicksort_mid3),
        ("with insurance", introsort), ("heapsort", lambda a: heapsort(a, 0, len(a) - 1)), ("Python's sorted", list.sort)]

if __name__ == "__main__":
    n = int(sys.argv[1]) if sys.argv[1:] and sys.argv[1].isascii() and sys.argv[1].isdigit() else 400
    print(f"questions for {n} values:")
    for name, sort in WAYS:
        random.seed(36)
        try:
            print(f"{name:16} {attack(sort, n)[0]:9,}")
        except RecursionError:
            print(f"{name:16} RecursionError: more calls inside each other than Python allows")
