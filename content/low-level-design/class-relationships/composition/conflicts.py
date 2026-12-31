# How often a change to one order is refused because another one came first: python3 conflicts.py
import random

READ_TO_WRITE = 0.050                                  # seconds between reading the version and writing the next one
print("changes/s   by hand   simulated")
for rate in (0.1, 1, 5, 20):
    dice, read, last_write, refused, tries = random.Random(7), 0.0, -1.0, 0, 200000
    for _ in range(tries):
        read += dice.expovariate(rate)                 # changes come at random times
        if last_write > read:                          # somebody writes after our read and before our write
            refused += 1
        else:
            last_write = read + READ_TO_WRITE
    others = rate * READ_TO_WRITE                      # so many come on average while one change is under way
    by_hand = others / (1 + others)
    assert abs(refused / tries - by_hand) < 0.01
    print(f"{rate:9}   {by_hand:7.1%}   {refused / tries:9.1%}")
