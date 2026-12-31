# Exercise 2: two fields that follow each other, centimeters and inches.
# Run: python3 ex2.py
from step1 import Ice
from step3 import OneRound

def follow(make, start):
    cm, inch, calls = make(), make(), []
    cm.subscribe(lambda v: (calls.append("cm"), inch.set(round(v / 2.54, 1))))
    inch.subscribe(lambda v: (calls.append("inch"), cm.set(round(v * 2.54, 1))))
    try:
        cm.set(start)
        return f"{len(calls)} calls, {cm.news} cm = {inch.news} in"
    except RecursionError:
        return "RecursionError"

print("plain loop:            ", follow(Ice, 15.0))
print("equal value, no news:  ", follow(OneRound, 15.0))
print("somebody types 15.1:   ", follow(OneRound, 15.1))
