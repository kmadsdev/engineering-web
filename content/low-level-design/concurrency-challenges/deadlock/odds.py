# How often do two transfers meet head-on? Run: python3 odds.py
import random

def per_second(transfers, gap, accounts, hot=(0, 0.0)):
    """gap: seconds with one lock in the hand. hot: this many accounts get this share of all traffic."""
    many, share = hot
    same = (share / many) ** 2 * many + ((1 - share) / (accounts - many)) ** 2 * (accounts - many) if many else 1 / accounts
    return transfers ** 2 * gap * same ** 2          # pairs that overlap in time x both accounts are the same, the other way round

def gray(transfers, action, accounts, locks=2):      # equation (5) of Gray, Helland, O'Neil and Shasha, 1996
    return transfers ** 2 * action * locks ** 5 / (4 * accounts ** 2)

def played(accounts, gap, transfers, seed, seconds):
    """Plays transfers that begin at random moments. Counts pairs in opposite directions that overlap while both hold one."""
    rnd, now, circles, lately = random.Random(seed), 0.0, 0, []
    while now < seconds:
        now += rnd.expovariate(transfers)
        a, b = rnd.sample(range(accounts), 2)
        lately = [(t, x, y) for t, x, y in lately if now - t < gap]
        circles += sum((x, y) == (b, a) for _, x, y in lately)
        lately.append((now, a, b))
    return circles / seconds

DAY = 86_400
print("5,000 transfers a second, 10,000 accounts")
for name, gap in (("1 ms (a question to a database)", 1e-3), ("1 µs (work in memory)", 1e-6)):
    print(f"  gap {name:32} {per_second(5000, gap, 10_000) * DAY:10.3f} circles a day")
print(f"  gap 1 ms, 100 accounts get half of all  {per_second(5000, 1e-3, 10_000, (100, 0.5)) * DAY:8,.0f} circles a day")
print(f"  gap 1 ms, 10 times the traffic          {per_second(50_000, 1e-3, 10_000) * DAY:8,.0f} circles a day")
print(f"  Gray's formula for 2 locks and 1 ms     {gray(5000, 1e-3, 10_000) * DAY:8,.0f} circles a day, {gray(5000, 1e-3, 10_000) / per_second(5000, 1e-3, 10_000):.0f} times as many")
assert abs(per_second(5000, 1e-3, 10_000) - 5000 * 5000 * 0.001 / 10_000 ** 2) < 1e-12
seen, formula = played(100, 1e-3, 5000, 7, 40), per_second(5000, 1e-3, 100)
print(f"played with 100 accounts for 40 s: {seen:.2f} a second, the formula says {formula:.2f}")
assert abs(seen / formula - 1) < 0.25
