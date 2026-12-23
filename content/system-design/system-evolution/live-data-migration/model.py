# The numbers of the move of Maré's orders. Run: python3 model.py races | losses | sample | copy | log
import math, random, sys

ROWS, BYTES, DAY = 1_300_000_000, 4e12, 86_400
ORDERS = 1_000_000                     # a day. Each is written 4 times: placed, paid, shipped, delivered
AFTER = [0, 60, DAY, 3 * DAY]          # seconds after the order was placed (set)
CHANGES = 4 * ORDERS / DAY             # 46.3 writes/s
UPDATES = 3 * ORDERS / DAY             # 34.7 changes/s of an order that exists already

def lost(hand):                        # orders that change while a copy is in the job's hand for `hand` seconds
    waits = [b - a for a, b in zip(AFTER, AFTER[1:])]        # how long an order waits for its next change
    return sum(ORDERS / DAY * min(hand, w) for w in waits)

def differ(day, per_day, seed=None):   # orders that differ after `day` days, if `per_day` second writes get lost
    each = per_day / 4                 # as many of each kind; the next change repairs an order, the last one stays
    waits = [60, DAY - 60, 2 * DAY, math.inf]
    if seed is None:                   # the formula. With a seed: losses at random times, counted one by one
        return sum(each * min(day, w / DAY) for w in waits)
    rng, wrong = random.Random(seed), 0
    for w in waits:
        t = rng.expovariate(each)
        while t < day:
            wrong += day - t < w / DAY
            t += rng.expovariate(each)
    return wrong

def look(p, share=0.95):               # rows to compare until one wrong row is seen with this chance
    return math.ceil(math.log(1 - share) / math.log(1 - p))

def main(part):
    if part == "races":
        print("time in hand      orders that change meanwhile")
        for name, s in [("0.12 s", 0.12), ("0.2 s", 0.2), ("1 minute", 60), ("1 hour", 3600), ("1 day", DAY), ("3 days", 3 * DAY)]:
            print(f"{name:10} {lost(s):18,.0f}")
        assert abs(lost(0.12) - UPDATES * 0.12) < 1e-9 and round(lost(0.12)) == 4
        assert lost(3 * DAY) == 3 * ORDERS                   # every order that isn't delivered yet
    if part == "losses":
        mean = lambda d, per_day: sum(differ(d, per_day, s) for s in range(1000)) / 1000
        print("day   no retry: formula, 1,000 runs   with retry: formula, 1,000 runs   log")
        for d in (1, 7, 14, 63):
            print(f"{d:3} {differ(d, 40):17.0f} {mean(d, 40):11.0f} {differ(d, 4):21.0f} {mean(d, 4):11.0f} {CHANGES * 0.5:7.0f}")
        assert abs(7 * 4 * ORDERS / 100_000 - 280) < 1e-9 and round(differ(7, 40)) == 10 * 7 + 10 * 1 + 10 * 2
        behind = CHANGES * 60 * 3600                         # a weekend without the follower, then 2,000 changes/s
        print(f"60 hours without the follower: {behind / 1e6:.0f} M changes, caught up after {behind / (2000 - CHANGES) / 3600:.1f} hours")
    if part == "sample":
        for name, p in [("1 in 100", 0.01), ("1 in 1,000", 1e-3), ("1 in 100,000", 1e-5), ("100 in 1.3 billion", 100 / ROWS)]:
            print(f"wrong: {name:20} compare {look(p):12,} rows for 95 %   (3 / share = {3 / p:12,.0f})")
        print(f"all orders written in a day: 4,000,000 / 5,000 per s = {4 * ORDERS / 5000 / 60:.0f} minutes")
    if part == "copy":
        for rate in (1000, 5000, 20000):
            print(f"{rate:6,} rows/s = {rate * BYTES / ROWS / 1e6:5.1f} MB/s   {ROWS / rate / DAY:5.1f} days = {ROWS / rate / 3600:4.0f} hours")
        print(f"{ROWS / 1000 / 1e6:.1f} M batches of 1,000 rows, sums of 16 bytes: {ROWS / 1000 * 16 / 1e6:.0f} MB from each server instead of 4 TB of rows")
    if part == "log":
        rate = CHANGES * 4000          # 4 KB of log per change (set)
        print(f"{CHANGES:.1f} changes/s x 4 KB = {rate / 1e3:.0f} KB/s = {rate * DAY / 1e9:.0f} GB a day, {rate * 60 * 3600 / 1e9:.0f} GB in a weekend of 60 hours")
        print(f"switch of 0.8 s: {CHANGES * 4 * 0.8:.0f} changes wait at the evening peak, {CHANGES / 4 * 0.8:.0f} at four in the morning")

if __name__ == "__main__":
    for part in sys.argv[1:]:
        main(part)
