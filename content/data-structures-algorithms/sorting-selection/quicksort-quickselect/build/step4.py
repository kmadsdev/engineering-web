# With insurance: no input makes it slow, and the stack stays small. python3 step4.py
import random
from step3 import split3, looks


def heapsort(a, lo, hi):
    """The slow but safe one: about 2 n log2 n comparisons at most, whatever the input."""
    def sink(i, n):
        while 2 * i + 1 < n:
            c = 2 * i + 1
            if c + 1 < n and a[lo + c] < a[lo + c + 1]:
                c += 1
            if not a[lo + i] < a[lo + c]:
                return
            a[lo + i], a[lo + c] = a[lo + c], a[lo + i]
            i = c
    n = hi - lo + 1
    for i in range(n // 2 - 1, -1, -1):
        sink(i, n)
    for end in range(n - 1, 0, -1):
        a[lo], a[lo + end] = a[lo + end], a[lo]
        sink(0, end)


def insertion(a, lo, hi):
    for i in range(lo + 1, hi + 1):
        x = a[i]
        while i > lo and x < a[i - 1]:
            a[i] = a[i - 1]
            i -= 1
        a[i] = x


def introsort(a, lo=0, hi=None, limit=None):
    hi = len(a) - 1 if hi is None else hi
    limit = 2 * (hi - lo + 1).bit_length() if limit is None else limit
    while hi - lo >= 16:
        if limit == 0:                    # too many bad splits: stop guessing
            return heapsort(a, lo, hi)
        limit -= 1
        l, r = split3(a, lo, hi, a[random.randint(lo, hi)])
        if l - lo < hi - r:               # a call for the smaller side,
            introsort(a, lo, l - 1, limit)
            lo = r + 1                    # and the larger one in this same loop
        else:
            introsort(a, r + 1, hi, limit)
            hi = l - 1
    insertion(a, lo, hi)


if __name__ == "__main__":
    random.seed(36)
    print("400 in mixed order:", looks(introsort, random.sample(range(400), 400)), "comparisons")
    print("400 in order:      ", looks(introsort, range(400)))
