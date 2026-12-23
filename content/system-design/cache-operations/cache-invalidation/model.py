"""The sums of the page. Run: python3 model.py          (needs numpy)"""
import math, random
import numpy as np

DAY = 86_400
READS, KEYS, DELETES = 100_000, 40_000_000, 480          # per second, copies, per second and region
ranks = np.arange(1, KEYS + 1, dtype=np.float64)
rate = ranks ** -0.8
rate *= READS / rate.sum()                               # reads per second of each fragment

def misses(expiry): return float((1 / (expiry + 1 / rate)).sum())
def wrong(loss, expiry): return DELETES * loss * expiry / 2

def left(lam=DELETES * DAY / KEYS):
    """Mean days for which a wrong copy stays, if the next change of its row repairs it: from the race, from a lost delete.
    Changes are spread evenly over all fragments, lam of them a day for each, and the life is a day."""
    return (1 - math.exp(-lam)) / lam, 1 / lam - math.exp(-lam) / (1 - math.exp(-lam))

def simulate_left(share=0.01, keys=20_000, days=60, lam=DELETES * DAY / KEYS):
    """The same with single copies: a share of the changes is lost, and an equal share ends in the race."""
    rng, days_wrong = random.Random(3), {"race": 0.0, "lost": 0.0}
    for _ in range(keys):
        now, made, bad = 0.0, -rng.random(), None
        while now < days:
            change = now + rng.expovariate(lam)
            if bad: days_wrong[bad] += max(0, min(change, made + 1, days) - now)      # until the next change or its end
            while made + 1 < change: made += 1                                        # it ends and is made again, right
            now, dice = change, rng.random()
            bad = "lost" if dice < share else "race" if dice < 2 * share else None
            if bad != "lost": made = now
    return [days_wrong[k] / (lam * keys * days * share) for k in ("race", "lost")]

def simulate(loss, expiry, days, seed=81):
    """Lost deletes hit copies of a random age. Each stays wrong for the rest of its life."""
    rng = random.Random(seed)
    lost = int(DELETES * loss * days * DAY)
    events = sorted((rng.random() * days * DAY, rng.random() * expiry) for _ in range(lost))
    return sum(min(left, days * DAY - t) for t, left in events) / (days * DAY)     # mean number at any moment

if __name__ == "__main__":
    a_day = DELETES * DAY
    print(f"deletes a day {a_day / 1e6:.1f} M, lost at one in a million {a_day / 1e6:.0f} a day")
    print("\nexpiry     misses/s by expiry   wrong copies at any moment, one delete lost in")
    print("                                   1,000,000     100,000      10,000")
    for name, e in [("1 min", 60), ("1 h", 3600), ("6 h", 6 * 3600), ("1 day", DAY), ("7 days", 7 * DAY), ("30 days", 30 * DAY)]:
        print(f"{name:9} {misses(e):12,.0f}          " + "".join(f"{wrong(p, e):12,.3g}" if wrong(p, e) < 100 else f"{wrong(p, e):12,.0f}" for p in (1e-6, 1e-5, 1e-4)))
    assert abs(wrong(1e-6, DAY) - 41.472 / 2) < 1e-6
    print(f"\nsimulated for 1 day and one in a million: {simulate(1e-6, DAY, 400):.1f}, by hand {wrong(1e-6, DAY):.1f}")
    print(f"\none lost delete on the hottest fragment ({rate[0]:.0f} reads/s): {rate[0] * DAY / 2 / 1e6:.1f} M wrong answers until it expires")
    print(f"one on an average fragment ({READS / KEYS} reads/s): {READS / KEYS * DAY / 2:.0f}")
    w, mean = 0.011, READS / KEYS
    race, lost = a_day * float((1 - np.exp(-rate * w)).mean()), a_day * 1e-6
    print(f"\nwrong fills a day in Virginia at a lag of 70 ms: {race:,.0f}, by hand {a_day * mean * w:,.0f}")
    there = race + wrong(1e-6, DAY)                      # each of them is new and stays for a whole day
    print(f"wrong in Virginia at any moment, at most: {race:,.0f} + {wrong(1e-6, DAY):.0f} = {there:,.0f}")
    print(f"one look after a change in {a_day / (race + lost):,.0f} finds one, consistent {1 - (race + lost) / a_day:.4%}")
    stay, seen = left(), simulate_left()
    now, only = race * stay[0] + lost * stay[1], lost * stay[1]
    assert abs(stay[0] - seen[0]) < 0.02 and abs(stay[1] - seen[1]) < 0.02
    print(f"with repairs by the next change a wrong copy stays {stay[0]:.2f} days (race) or {stay[1]:.2f} (lost), simulated {seen[0]:.2f} and {seen[1]:.2f}")
    print(f"that leaves {race * stay[0]:,.0f} + {only:.0f} = {now:,.0f} in Virginia, one random look in {KEYS / now:,.0f}, and {only:.0f} in Sao Paulo, one in {KEYS / only / 1e6:.1f} M")
    print(f"wrong fills a day if the lag were always 200 ms: {a_day * float((1 - np.exp(-rate * 0.141)).mean()):,.0f}")
    print(f"no deletes at all: {wrong(1, DAY) / 1e6:.1f} M wrong at most, {KEYS * (1 - stay[0]) / 1e6:.1f} M with changes spread evenly")
    print(f"ten nines: one wrong in {1e10 / a_day:.0f} days")
    push = b">2\r\n$10\r\ninvalidate\r\n*1\r\n$10\r\ncard:88121\r\n"
    print(f"\ninvalidation message {len(push)} bytes; to 40 processes {DELETES * 40:,} a second, {DELETES * 40 * len(push) / 1e6:.2f} MB/s")
    print(f"3 s without a connection: {3 * DELETES:,} messages missed")
