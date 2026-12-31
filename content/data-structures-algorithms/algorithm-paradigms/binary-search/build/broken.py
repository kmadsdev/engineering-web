# Quim's two rules in place of first_yes. The test finds the shortest list that shows each fault.
from itertools import combinations_with_replacement
import step2

def rule_1(lo, hi, yes):                 # the right finger goes next to the picture
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if yes(mid): hi = mid - 1
        else: lo = mid
    return hi

def rule_2(lo, hi, yes):                 # stop only when both fingers are on one position
    for _ in range(100):
        if lo == hi: return hi
        mid = (lo + hi) // 2
        if mid >= 0 and yes(mid): hi = mid
        else: lo = mid
    return "no end"

def test():
    for n in range(9):
        for a in combinations_with_replacement(range(2, 18, 2), n):
            for x in range(1, 18):
                got, right = step2.lower(a, x), sum(v < x for v in a)
                if got != right: return f"list {list(a)}, x = {x}: {got} instead of {right}"
    return "no fault found"

for rule in (rule_1, rule_2, step2.first_yes):
    step2.first_yes = rule
    print(f"{rule.__name__:10} {test()}")
