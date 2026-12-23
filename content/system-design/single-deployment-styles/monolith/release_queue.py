# How long a finished change waits for the one pipeline. Run: python3 release_queue.py
# Model (set): 40 h a week, a release takes 30 min, 5 % are bad and cost 120 min more, 1.5 changes per engineer and week.
import random

WEEK, RELEASE, BAD, REPAIR, EACH = 40 * 60, 30, 0.05, 120, 1.5
BUILD, TESTS, ROLLOUT = 4, 18, 4 * 2              # the 30 min: 4 servers, one after the other, 2 min each

def service(train=1, release=RELEASE):
    """mean and mean square of the minutes that one train holds the pipeline"""
    bad = 1 - (1 - BAD) ** train
    return release + bad * REPAIR, (1 - bad) * release**2 + bad * (release + REPAIR) ** 2, bad

def wait(engineers, train=1, release=RELEASE):
    """busy share, minutes in line (Pollaczek-Khinchine: arrivals at random, one at a time)"""
    mean, square, _ = service(train, release)
    rate = engineers * EACH / train / WEEK
    busy = rate * mean
    return busy, (rate * square / (2 * (1 - busy)) if busy < 1 else float("inf"))

def capacity(train, release=RELEASE):
    return train * WEEK / service(train, release)[0]

def simulate(engineers, most=1, n=400_000):
    """minutes in line if each train takes along whoever is waiting, but no more than `most`"""
    dice, now, at = random.Random(7), 0.0, []
    for _ in range(n):
        now += dice.expovariate(engineers * EACH / WEEK)
        at.append(now)
    free = total = i = 0
    while i < n:
        start, j = max(free, at[i]), i
        while j < n and j - i < most and at[j] <= start:
            total += start - at[j]
            j += 1
        bad = dice.random() < 1 - (1 - BAD) ** (j - i)
        free, i = start + RELEASE + bad * REPAIR, j
    return total / n

assert round(service()[0], 6) == 36 and round(service()[1], 6) == 1980      # 30 + 0.05 x 120, 0.95 x 900 + 0.05 x 22,500
assert abs(wait(40)[1] - 0.025 * 1980 / (2 * 0.1)) < 1e-6                   # 247.5 min by hand
assert round(capacity(1), 1) == 66.7 and round(capacity(1) / EACH, 1) == 44.4

if __name__ == "__main__":
    print("engineers  changes/week  pipeline busy  wait in line   simulated")
    for people in (14, 30, 40, 60):
        busy, line = wait(people)
        text = f"{line:8.0f} min {simulate(people):8.0f} min" if busy < 1 else "  grows by %.0f changes a week" % (people * EACH - capacity(1))
        print(f"{people:9} {people * EACH:13.0f} {busy:14.0%} {text}")
    assert BUILD + TESTS + ROLLOUT == RELEASE
    print("\nrelease takes  changes a week  full with  80 % busy with  60 people wait")
    for minutes in (10, BUILD + TESTS / 4 + ROLLOUT, 30, 60):
        fits = capacity(1, minutes)
        print(f"{minutes:9} min {fits:15.0f} {fits / EACH:6.0f} people {0.8 * fits / EACH:8.0f} people" + (f"{wait(60, 1, minutes)[1]:12.0f} min" if fits > 60 * EACH else "        no end"))
    print("\n                      arrive in a week, if a bad train  wait in line")
    print("train of  bad trains   loses one    goes back whole    with 60 people")
    for train in (1, 2, 4, 8, 10, 15, 30):
        bad, fits = service(train)[2], capacity(train)
        line = f"{simulate(60, train):8.0f} min" if fits > 60 * EACH else "    no end"
        print(f"{train:8} {bad:10.0%} {fits * (1 - BAD):12.0f} {fits * (1 - bad):16.0f}    {line}")
