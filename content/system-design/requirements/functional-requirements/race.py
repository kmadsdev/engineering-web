# How often do "cancel" and "label printed" meet on one order? Run: python3 race.py
# Set: 6,000 presses a day hit an order that's being picked, picking takes 40 minutes, 8 ms lie between look and write.
import random
PRESSES, PICKING_S, DAYS = 6000, 40 * 60, 365

def a_day(window_s):                               # presses that fall into the window, spread evenly over the 40 minutes
    return PRESSES * window_s / PICKING_S

for name, window in [("only the page looked, 60 s ago", 60.0), ("server looks, writes 8 ms later", 0.016), ("look and write in one statement", 0.0)]:
    print(f"{name:32} window {window:6.3f} s   {a_day(window):7.2f} a day   {a_day(window) * DAYS:8,.1f} a year")
assert a_day(60) == 150 and abs(a_day(0.016) * DAYS - 14.6) < 1e-9

rng, throws, near = random.Random(1), 1_000_000, 0.24    # the same by dice, thrown only into the 0.24 s around the label
met = sum(abs(rng.uniform(-near / 2, near / 2)) < 0.008 for _ in range(throws)) / throws
print(f"by dice, for the 8 ms: {a_day(near) * met * DAYS:.1f} a year")
