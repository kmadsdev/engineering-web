# Step 3: roll dice. How much later is a picture complete, if every packet can get lost?
# Run: python3 step3.py 0.1        (percent of packets lost)
import math
import random
import sys
from step1 import TOTAL, hand_out
from step2 import DESIGNS, arrivals, done
from typed import percent

CLEAN = done(arrivals((), DESIGNS["streams"][0]))      # when the pictures are complete without a loss


def roll(rate, dice):
    """The packets that get lost on one page, and how often each repair is lost too."""
    lost, n = {}, 0
    while True:
        n += 1 + int(math.log(1 - dice.random()) / math.log(1 - rate))    # packets until the next loss
        if n > TOTAL:
            return lost
        lost[n] = 0
        while dice.random() < rate:
            lost[n] += 1


def later(lost, design, again=None):
    """By how many ms is each of the six pictures late?"""
    connection, line = DESIGNS[design]
    return [a - b for a, b in zip(done(hand_out(arrivals(lost, connection, again=again), line)), CLEAN)]


def average(rate, pages=4000, seed=1):
    dice, total = random.Random(seed), dict.fromkeys(DESIGNS, 0)
    for _ in range(pages):
        lost = roll(rate, dice)
        if lost:                                      # the same losses for all three
            for design in DESIGNS:
                total[design] += sum(later(lost, design, lost)) / 6
    return {design: t / pages for design, t in total.items()}


if __name__ == "__main__":
    rate = percent(sys.argv[1:])
    print(f"{rate} % of the packets lost, 4000 pages of six pictures. A picture is late by")
    for design, ms in average(rate / 100).items():
        print(f"  {design:16} {ms:6.1f} ms on average")
