"""Exercise 1: what does each new arrow cost? Run: python3 ex1.py"""
from step1 import ARROWS, MINUTES
from step2 import APOLLINE, DRAGAN
from step3 import longest

for name, new in (("before", []), ("with Dragan's arrow", [DRAGAN]), ("with Apolline's arrow", [APOLLINE])):
    minutes, chain = longest(MINUTES, ARROWS + new)
    print(f"{name}: {minutes} minutes, {' -> '.join(chain)}")
