# Exercise 2: how many links are there? Twenty names found on the web answer it. Run: python3 answer2.py
import random
from step1 import base62, number
from step5 import shuffle

LINKS = 18_260_734_648                       # what the rival wants to know
rng = random.Random(8)
found = [rng.randint(1, LINKS) for _ in range(20)]

def guess(names):
    largest = max(number(name) for name in names)
    return largest + largest / len(names) - 1

print(f"names from step 1: {guess([base62(n, 7) for n in found]):21,.0f}")
print(f"names from step 5: {guess([base62(shuffle(n), 7) for n in found]):21,.0f}")
print(f"the truth:         {LINKS:21,}")
