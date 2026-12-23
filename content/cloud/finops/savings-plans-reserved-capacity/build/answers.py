"""Answers to the exercises. Run: python3 answers.py 1 | 2 | 3 | 4"""
import sys
from step1 import COURSES, DAYS, WEEKDAYS, best
from step3 import OFF, PRICE, RATE, month
from step4 import bill, usage
from step5 import days


def one():
    for off in (0.20, 0.28, 0.40, 0.60):
        print(f"{off:.0%} off: must be used on {1 - off:.0%} of the days, best order {best(DAYS, 1 - off)}")


def two():
    closed = WEEKDAYS + COURSES + [0] * 8                 # the canteen is closed on weekends
    for off in (0.25, 0.26, 0.27, 0.28):
        print(f"{off:.0%} off: best order {best(closed, 1 - off)}")


def three():
    for count in (1, 2, 4, 12):
        parts, saved = [7500 / count] * count, 0
        for now in range(1, 13):
            if now > 1 and (now - 1) % (12 // count) == 0:      # a part has ended: sign only what's still needed
                ended = parts.pop(0)
                parts.append(max(0, min(ended, best(days(now - 1), 1 - OFF) - sum(parts))))
            saved += month(0, days(now))[0] - month(sum(parts), days(now))[0]
        print(f"{count:2} parts: saved {saved:,.0f} in the year with the fall")


def four():
    rows = usage(3)
    machines = [(name, dollars, 0.34) for name, dollars, off in rows if name == "machines"]
    (first,), left = bill(machines, 150.00)                # the narrow promise goes first
    print(f"family plan  150.00: machines take {first[2]:.2f}, left {left:.2f}, not covered yet {first[3]:.2f} at list price")
    rest = [(name, first[3] if name == "machines" else dollars, off) for name, dollars, off in rows]
    lines, left = bill(rest, 7500 * RATE - 150.00)
    for name, off, taken, bare in lines:
        print(f"compute plan 109.20: {name} take {taken:.2f}, at list price {bare:.2f}")
    print(f"lost {left:.2f}")
    for off in (OFF, 0.34):
        level = best(days(1), 1 - off)
        print(f"{off:.0%} off everything: best level {level:,} vCPU, a promise of {level * PRICE * (1 - off):.2f} an hour")


if __name__ == "__main__":
    {"1": one, "2": two, "3": three, "4": four}[sys.argv[1]]()
