"""Step 3: the same two functions, for a ticket shop with thousands of processors."""
from math import cos, pi
from step1 import best
from step2 import cost

PRICE, OFF, MONTH = 0.048, 0.28, 730       # dollars per vCPU and hour, discount, hours in a month
RATE = PRICE * (1 - OFF)


def load(hour, factor=1.0):
    """vCPUs that run on average between hour and hour + 1. Low at 03:00, high at 15:00."""
    minutes = [hour + (m + 0.5) / 60 for m in range(60)]
    curve = [6000 + 14000 * ((1 - cos(2 * pi * (t - 3) / 24)) / 2) ** 1.466 for t in minutes]
    return round(factor * sum(curve) / 60)


def month(level, day):
    """Cost of a month of such days, share of the promise that was used, share of the load it covered."""
    used = sum(min(level, now) for now in day)
    return cost(level, day, RATE, PRICE) * MONTH / 24, used / (level * 24) if level else 1, used / sum(day)


if __name__ == "__main__":
    DAY = [load(hour) for hour in range(24)]
    top = best(DAY, 1 - OFF)
    print(f"night {min(DAY)}, average {sum(DAY) / 24:.0f}, peak {max(DAY)}, best level {top}")
    print(" level   $ a month    saved   used  covered")
    for level in (0, 3000, 6000, top, 7500, 9000, 12000, 15000, 18000):
        dollars, used, covered = month(level, DAY)
        print(f"{level:6}  {dollars:10,.0f} {month(0, DAY)[0] - dollars:8,.0f}  {used:5.1%}  {covered:5.1%}")
