# How many looks? Formula against counting.
from math import ceil, floor, log2
import sys; sys.path.insert(0, "build")
from step1 import first_yes

def looks(gap, answer):                # gap = hi - lo = number of possible answers
    n = [0]
    def yes(p): n[0] += 1; return p >= answer
    first_yes(0, gap, yes)
    return n[0]

for gap in range(1, 1025):
    counts = [looks(gap, answer) for answer in range(1, gap + 1)]
    assert max(counts) == ceil(log2(gap)) and min(counts) == floor(log2(gap))
c = [looks(480, a) for a in range(1, 481)]
print(f"480 pictures: {c.count(8)} of them need 8 looks, {c.count(9)} need 9, mean {sum(c) / 480:.2f}")
print("            n   walk, mean      looks at most")
for n in (10, 100, 1_000, 1_000_000, 1_048_575, 1_048_576, 1_000_000_000):
    print(f"{n:13,}  {(n + 1) / 2:11,.0f}  {n.bit_length():5}")
    assert n.bit_length() == ceil(log2(n + 1))
full = early = 0
for k in range(1000):                  # each of 1,000 different values is searched once
    asked = []
    first_yes(-1, 1000, lambda p: asked.append(p) or p >= k)
    full += len(asked); early += asked.index(k) + 1
print(f"1,000 values, each searched once: {full / 1000:.2f} looks on average, {early / 1000:.2f} with a stop at the first equal value")
