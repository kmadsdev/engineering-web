# Every variant against a plain walk, on all small lists.
from itertools import combinations_with_replacement
from step1 import first_yes
from step2 import contains, count, first, last, lower, upper

def walk(a, yes):                      # too simple to be wrong
    for i in range(len(a)):
        if yes(a[i]):
            return i
    return len(a)

lists = questions = 0
for n in range(9):                                                   # lengths 0 to 8
    for a in combinations_with_replacement(range(2, 18, 2), n):      # sorted, with equal values
        lists += 1
        for x in range(1, 18):                                       # each value, each gap, both ends
            questions += 1
            low, high = walk(a, lambda v: v >= x), walk(a, lambda v: v > x)
            there = x in a
            assert lower(a, x) == low and upper(a, x) == high
            assert contains(a, x) == there
            assert first(a, x) == (a.index(x) if there else None)
            assert last(a, x) == (n - 1 - a[::-1].index(x) if there else None)
            assert count(a, x) == a.count(x)
print(f"{lists:,} lists, {questions:,} questions, no difference")
