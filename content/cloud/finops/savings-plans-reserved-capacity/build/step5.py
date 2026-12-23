"""Step 5: in month five the load falls by 30 %. One promise for a year, or four that end in turn?"""
import sys
from step1 import best
from step3 import OFF, load, month

FALL = 5 if "steady" not in sys.argv else 99        # the month in which it happens
BIG = 12000 if "average" in sys.argv else 7500


def days(now):
    return [load(hour, 0.7 if now >= FALL else 1.0) for hour in range(24)]


def ladder(now, parts):
    """After months 3, 6, 9 and 12 one part ends. Renew it only as far as last month's load asks for."""
    if now > 1 and now % 3 == 1:
        ended = parts.pop(0)
        wanted = best(days(now - 1), 1 - OFF)
        parts.append(max(0, min(ended, wanted - sum(parts))))
    return sum(parts)


if __name__ == "__main__":
    parts, total = [BIG / 4] * 4, [0, 0]
    print("month  no promise |    one  saved |   four  saved")
    for now in range(1, 13):
        plain = month(0, days(now))[0]
        four = ladder(now, parts)
        saved = [plain - month(level, days(now))[0] for level in (BIG, four)]
        total = [a + b for a, b in zip(total, saved)]
        print(f"{now:5}  {plain:10,.0f} | {BIG:6,} {saved[0]:6,.0f} | {four:6,.0f} {saved[1]:6,.0f}")
    print(f"saved in the year: one {total[0]:,.0f}, four {total[1]:,.0f}")
