# renewals.py: how many tries fit into a lease of 10 s, and how many leases a day are lost
# by 10,000 holders if each try fails with 1 %, independently. Checked by a simulation at 20 %.
import random

SAFE, HOLDERS = 9.996, 10_000


def tries(every):
    return sum(1 for n in range(1, 100) if n * every < SAFE)


def retried(every, pause=0.5):                     # after a failed try again every 0.5 s
    t = every
    while t + pause < SAFE:
        t += pause
    return t - every                              # the outage began just before `every`


def simulate(every, p, rounds, rng):
    lost = failed = 0
    for _ in range(rounds):
        failed = failed + 1 if rng.random() < p else 0
        if failed == tries(every):
            lost, failed = lost + 1, 0            # it gets a new lease and starts again
    return lost / rounds


print("every   tries   outage survived   the same, retrying every 0.5 s   questions/s   leases lost a day at 1 %")
for every in (1, 3, 4, 5):
    n, p = tries(every), 0.01
    a_day = HOLDERS * 86_400 / every * p ** n * (1 - p) / (1 - p ** n)
    print(f"{every:3} s {n:7} {(n - 1) * every:13} s {retried(every):29.1f} s {HOLDERS / every:13,.0f} {a_day:20,.0f}")
rng = random.Random(39)
for every in (3, 4, 5):
    n, p = tries(every), 0.2
    formula, seen = p ** n * (1 - p) / (1 - p ** n), simulate(every, p, 2_000_000, rng)
    assert abs(seen / formula - 1) < 0.05, (every, seen, formula)
