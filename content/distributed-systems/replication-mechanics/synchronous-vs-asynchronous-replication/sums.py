# The sums of the page, one per word: python3 sums.py latency | uptime | pool | stall
import math, random, sys

FLUSH50, FLUSH99, CITY, FAR = 0.9, 12.0, 0.6, 90.0
WRITES, POOL = 5_000, 100
SIGMA = math.log(FLUSH99 / FLUSH50) / 2.3263                  # a lognormal flush with p50 0.9 and p99 12 ms

def latency():
    """200,000 commits per level. Every flush is drawn anew, the network always takes the same time."""
    random.seed(48)
    flush = lambda: FLUSH50 * math.exp(SIGMA * random.gauss(0, 1))
    levels = {"local": lambda: flush(),
              "remote_write, F1": lambda: flush() + CITY,
              "on, F1": lambda: flush() + CITY + flush(),
              "on, all of F1 F3": lambda: flush() + CITY + max(flush(), flush()),
              "on, any of F1 F3": lambda: flush() + CITY + min(flush(), flush()),
              "on, F2": lambda: flush() + FAR + flush()}
    print(f"{'level':<18}{'at medians':>11}{'p50':>8}{'p99':>8}  ms")
    at = {"local": 0.9, "remote_write, F1": 1.5, "on, F2": 91.8}
    for name, draw in levels.items():
        t = sorted(draw() for _ in range(200_000))
        print(f"{name:<18}{at.get(name, 2.4):>11.1f}{t[100_000]:>8.1f}{t[198_000]:>8.1f}")
        if name == "local": assert abs(t[198_000] - 12) < 0.4 and abs(t[100_000] - 0.9) < 0.02

def uptime():
    """Each server is up 99.9 % of the time, and they fail independently."""
    up, hours = 0.999, 8760
    print("Writes possible with")
    for name, p in (("the leader alone (nobody waits)", up), ("leader and F1 (wait for F1)", up ** 2),
                    ("leader, F1 and F3 (wait for all)", up ** 3), ("leader and any 1 of F1, F3", up * (1 - (1 - up) ** 2))):
        print(f"  {name:<36}{p * 100:9.4f} %   {hours * (1 - p):5.1f} h a year without")
    assert round(hours * (1 - up ** 2), 1) == 17.5

def pool():
    """How many commits are open at once (Little's law), and how many a pool of 100 connections can do."""
    mean = FLUSH50 * math.exp(SIGMA ** 2 / 2)                 # the average of a lognormal flush
    print(f"{'':<10}{'yes after':>10}{'open at 5,000/s':>18}{'100 connections':>18}{'one row':>12}")
    for words, flush in (("Every flush takes its normal 0.9 ms", FLUSH50), (f"With the slow flushes in it, on average {mean:.1f} ms each", mean)):
        print(words)
        for name, ms in (("local", flush), ("on, F1", flush + CITY + flush), ("on, F2", flush + FAR + flush)):
            print(f"  {name:<8}{ms:>7.1f} ms{WRITES * ms / 1000:>18,.1f}{POOL * 1000 / ms:>16,.0f}/s{1000 / ms:>10,.0f}/s")
    print(f"No answer at all: {POOL} connections are taken after {POOL / WRITES * 1000:.0f} ms")
    assert round(5000 * 0.0918) == 459 and round(WRITES * (FAR + 2 * mean) / 1000) == 467

def stall(rows=False):
    """F1 stands still from 100 to 300 ms. Commits that have a yes and that F1 doesn't have, and commits that wait."""
    CATCH_UP, step, out = 20_000, 1, []                       # commits a second that F1 can take in when it catches up
    behind = waiting = 0.0
    for ms in range(0, 501):
        out.append((ms, round(behind), round(waiting)))
        if 100 <= ms < 300:
            behind += WRITES * step / 1000                    # async: the leader goes on saying yes
            waiting = min(POOL, waiting + WRITES * step / 1000)   # sync: a client per connection, then no more
        else:
            behind = max(0, behind - (CATCH_UP - WRITES) * step / 1000)
            waiting = max(0, waiting - (CATCH_UP - WRITES) * step / 1000)
    if rows: return out
    print("    ms   async: told yes, F1 hasn't got it   sync: waiting, not told")
    for ms, b, w in out:
        if ms in (100, 120, 200, 300, 350, 400): print(f"{ms:>6}{b:>20,}{w:>30}")
    assert max(b for _, b, _ in out) == 1000 == WRITES * 0.2

if __name__ == "__main__":
    todo = {"latency": latency, "uptime": uptime, "pool": pool, "stall": stall}
    if len(sys.argv) != 2 or sys.argv[1] not in todo: sys.exit("one word, please: " + " | ".join(todo))
    todo[sys.argv[1]]()
