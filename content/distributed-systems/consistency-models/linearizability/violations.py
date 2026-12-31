# How often does a later reader get the older value, and what does it cost to rule that out?
# Three copies. A message takes 0.3 ms plus a wait in line (exponential, 0.1 ms on average).
# One message in 100 is lost and sent again after 5 ms. The value changes 10 times a second.
# Reader 1 asks. The moment it has its answer, reader 2 hears of it, and starts `gap` ms later.
# For each set of delays the program computes for how many ms per change the pair goes wrong.
# Run: python3 violations.py
import random
from math import exp

ONE_WAY, WAIT, LOSS, AGAIN, PERIOD = 0.3, 0.1, 0.01, 5.0, 100.0
GAPS = [0, 1, 2, 3, 4, 5, 6, 8, 10]
lot = random.Random(19)


def leg(lost=None, loss=LOSS):
    lost = lot.random() < loss if lost is None else lost
    return ONE_WAY + lot.expovariate(1 / WAIT) + AGAIN * lost


def look(ask, loss=LOSS):
    """Copies whose answers count, the ways out to them, and the time until the answer is there."""
    if ask == 1:
        i, out = lot.randrange(3), leg(loss=loss)
        return [i], {i: out}, out + leg(loss=loss)
    out = [leg(loss=loss) for _ in range(3)]
    back = sorted((out[i] + leg(loss=loss), i) for i in range(3))
    return [i for _, i in back[:2]], dict(enumerate(out)), back[1][0]


def per_million(ask, runs, loss=LOSS):
    """Pairs that go wrong, per million, for each gap. Every pattern of lost changes gets its weight."""
    total = [0.0] * len(GAPS)
    for pattern in range(8):
        lost = [pattern >> i & 1 for i in range(3)]
        weight = loss ** sum(lost) * (1 - loss) ** (3 - sum(lost))
        if not weight:
            continue
        for _ in range(runs):
            change = [leg(l) for l in lost]                       # when each copy gets the new value
            (q1, out1, took), (q2, out2, _) = look(ask, loss), look(ask, loss)
            new_from = min(change[i] - out1[i] for i in q1)       # starting later, reader 1 sees the new value
            for g, gap in enumerate(GAPS):
                old_until = min(change[i] - out2[i] for i in q2) - took - gap
                total[g] += weight * max(0.0, old_until - new_from) / runs
    return [1e6 * t / PERIOD for t in total]


def write_back(runs):
    """The same pairs, but reader 1 makes sure that two copies have its value. How many go wrong?"""
    wrong = second = 0
    for _ in range(runs):
        lost = [lot.random() < 0.3 for _ in range(3)]             # far more losses than above
        change = [leg(l) for l in lost]
        start = lot.uniform(-2, 8)
        q1, out1, took = look(2)
        sees = [change[i] <= start + out1[i] for i in q1]
        have = change[:]
        if any(sees):
            second += not all(sees)
            again = [start + took + leg() for _ in range(3)]
            have = [min(a, b) for a, b in zip(change, again)]
            took = sorted(a - start + leg() for a in again)[1]
        q2, out2, _ = look(2)
        wrong += any(sees) and not any(have[i] <= start + took + out2[i] for i in q2)
    return wrong, second


def times(runs):
    """How long a read takes: one copy, two of three, and two of three with a second round."""
    one = sorted(look(1)[2] for _ in range(runs))
    two = sorted(look(2)[2] for _ in range(runs))
    both = sorted(look(2)[2] + look(2)[2] for _ in range(runs))
    return [(x[runs // 2], x[int(runs * 0.99)], x[int(runs * 0.999)]) for x in (one, two, both)]


if __name__ == "__main__":
    # by hand, without losses, one copy each: the difference of two waits is longer than x with
    # chance e^(-x/m)/2, so the window is m/2 * e^(-0.6/m) * (1/2)^2, and 2 of 3 pairs ask two copies
    hand = 1e6 / PERIOD * 2 / 3 * WAIT / 2 * exp(-2 * ONE_WAY / WAIT) / 4
    run = per_million(1, 1_000_000, loss=0)[0]
    assert abs(run / hand - 1) < 0.05, (run, hand)
    print(f"no message lost, ask one copy: {run:.2f} per million, by hand {hand:.2f}")
    one, two = per_million(1, 40_000), per_million(2, 40_000)
    print("\npairs that go wrong, per million")
    print("gap in ms    ask one copy    ask two of three")
    for g, a, b in zip(GAPS, one, two):
        print(f"{g:6} {a:15.1f} {b:17.2f}")
    wrong, second = write_back(300_000)
    assert wrong == 0
    print(f"\nwith the second round: {wrong} of 300,000 pairs, although 30 of 100 changes were lost at first")
    print("\ntime of a read in ms       half take less   99 of 100   999 of 1,000")
    for name, row in zip(("one copy", "two of three", "two of three, two rounds"), times(200_000)):
        print(f"{name:26}" + "".join(f"{t:13.2f}" for t in row))
