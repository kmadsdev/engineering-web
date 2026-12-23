# Answers to the exercises. Run: python3 answers.py 2   (or 3, or 4)
import sys
from step2 import month, percentile, read
from step4 import DESIGNS, outages

def two():                                      # the p99 of each group of customers, not only of all
    rows = [r for r in read(month()) if r[0] == 201]
    for name in ("town", "hill"):
        ms = [r[1] for r in rows if r[2] == name]
        print(f"{name}: {len(ms):6,} orders, p99 {percentile(ms, 99):5,.0f} ms, {100 * sum(m <= 300 for m in ms) / len(ms):.1f} % within 300 ms")

def three():                                    # design C, but a release first goes to one machine in ten
    c = DESIGNS[2]
    for name, part in (("to all at once", 1), ("to a tenth first", 0.1)):
        year = sum(t * long * (part if kind == "bad release" else 1) for kind, t, long in outages(c))
        print(f"{name:17s} {year:6.1f} min a year = {year / 12:4.1f} a month = {100 - 100 * year / 12 / 43200:.3f} %")

def four():                                     # each second somebody writes the time into the original and reads it in the copy
    def behind(t):                              # seconds that the copy is behind: 20 ms, but 9 s while a big job runs
        return 9 if 3000 <= t < 3120 else 0.02
    ages = [behind(t) for t in range(86400)]
    print(f"worst {max(ages)} s, older than 5 s during {sum(a > 5 for a in ages)} of {len(ages):,} seconds, average {sum(ages) / len(ages):.3f} s")

globals()[{"2": "two", "3": "three", "4": "four"}[sys.argv[1]]]()
