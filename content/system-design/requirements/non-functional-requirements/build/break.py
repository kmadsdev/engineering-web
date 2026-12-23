# Break it: three ways to a wrong report. Run: python3 break.py average   or   february   or   own-log
import sys
from step2 import EACH, month, read
from step3 import TARGETS, measure, report

def show(lines, targets, use_average=False):
    rows = read(lines)
    got = measure(lines, {r[3] for r in rows}, 13814)
    if use_average:
        good = [r[1] for r in rows if r[0] == 201]
        got[TARGETS[0][0]] = sum(good) / len(good)
    report(got, targets)

if sys.argv[1] == "average":                    # two more banks become slow: 1.2 % instead of 0.4 % wait 3 s
    slow = []
    for line in month(outage=(0, 0, 0)):
        f = line.split()
        if int(f[6]) % 250 in (1, 2):
            f[4], f[5] = f"{float(f[4]) + 2.84:.3f}", "hill"
        slow.append(" ".join(f))
    show(slow, TARGETS[:1])
    print("the same month, with the average in the place of the p99:")
    show(slow, TARGETS[:1], use_average=True)
if sys.argv[1] == "february":                   # the same outage of 24 minutes at 11:00, in two months
    for days in (30, 28):
        lines = month(days, outage=(14, 11 * 60, 24))
        print(f"{days} days, {len(lines) * EACH / 1e6:.0f} M orders, {EACH * sum(r[0] != 201 for r in read(lines)):,} failed")
        show(lines, TARGETS[1:2])
if sys.argv[1] == "own-log":                    # the program was down, so it wrote nothing. The balancer in front of it did
    print("log of the balancer:")
    show(month(), TARGETS[1:2])
    print("log of the program itself:")
    show([line for line in month() if " 503 " not in line], TARGETS[1:2])
