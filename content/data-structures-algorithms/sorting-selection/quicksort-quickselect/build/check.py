# Every list of up to 7 places with the values 0 to 3, through everything built here. python3 check.py
import contextlib
import io
import random
from itertools import product
from step1 import line_up
from step2 import split, quicksort
from step3 import split3, quicksort3
from step4 import introsort, heapsort, insertion
from step5 import select

lists = places = 0
random.seed(1)
for n in range(8):
    for t in product(range(4), repeat=n):
        lists += 1
        right = sorted(t)
        with contextlib.redirect_stdout(io.StringIO()):       # step 1 talks, not here
            assert line_up(list(t)) == right
        for sort in (quicksort, quicksort3, introsort, lambda a: heapsort(a, 0, n - 1), lambda a: insertion(a, 0, n - 1)):
            a = list(t)
            sort(a)
            assert a == right, (t, a)
        if n:
            a = list(t)
            m = split(a, 0, n - 1)
            assert a[m] == t[0] and sorted(a) == right and max(a[:m + 1]) == a[m] == min(a[m:])
            for p in set(t):
                a = list(t)
                l, r = split3(a, 0, n - 1, p)
                assert all(x < p for x in a[:l]) and all(x == p for x in a[l:r + 1]) and all(x > p for x in a[r + 1:])
                assert l <= r and sorted(a) == right
        for k in range(n):
            places += 1
            a = list(t)
            assert select(a, k) == right[k] and sorted(a) == right and max(a[:k + 1]) == right[k] == min(a[k:])
print(f"{lists:,} lists sorted and split, {places:,} places selected: all right")
