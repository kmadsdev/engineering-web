"""Merge two neighbors inside one list, with a second table for the shorter one only. Run: python3 half.py"""
import itertools

def merge_inside(a, start, middle, end):
    """a[start:middle] and a[middle:end] are sorted. Returns how many places the second table had."""
    if middle - start <= end - middle:      # the left one is shorter: fill from the front
        table, i, j, k = a[start:middle], 0, middle, start
        while i < len(table):
            if j == end or table[i][0] <= a[j][0]:
                a[k] = table[i]
                i += 1
            else:
                a[k] = a[j]
                j += 1
            k += 1
    else:                                   # the right one is shorter: fill from the back
        table, i, j, k = a[middle:end], middle - 1, end - middle - 1, end - 1
        while j >= 0:
            if i < start or a[i][0] <= table[j][0]:
                a[k] = table[j]
                j -= 1
            else:
                a[k] = a[i]
                i -= 1
            k -= 1
    return len(table)

tried = 0
for left in range(6):
    for right in range(6):
        for days in itertools.product(itertools.combinations_with_replacement(range(3), left),
                                      itertools.combinations_with_replacement(range(3), right)):
            a = [(-1, "x")] + [(d, p) for p, d in enumerate(days[0] + days[1])] + [(9, "y")]
            want = [a[0]] + sorted(a[1:-1]) + [a[-1]]
            assert merge_inside(a, 1, 1 + left, 1 + left + right) == min(left, right)
            assert a == want
            tried += 1
print(tried, "pairs of piles merged in place, equal days in their old order")
a = [(day, "") for day in (1, 2, 5, 9, 3)]
print("table of", merge_inside(a, 0, 4, 5), "place:", [day for day, _ in a])
