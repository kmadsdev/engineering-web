# Exercise 2: a limit per second and one per day. Run: python3 ex_two.py
from step1 import Bucket

def take_both(first, second, now):
    first.take(0, now); second.take(0, now)                        # refill both, take nothing
    if first.tokens < 1 or second.tokens < 1:
        return False
    return first.take(1, now) and second.take(1, now)

def day():
    return Bucket(rate=100, size=200, now=0), Bucket(rate=0, size=50, now=0)

second, whole_day = day()
passed = sum(second.take(1, 0) and whole_day.take(1, 0) for _ in range(300))
print(f"one after the other: {passed} pass, {second.tokens} tokens left in the first bucket")
second, whole_day = day()
passed = sum(take_both(second, whole_day, 0) for _ in range(300))
print(f"both or none:        {passed} pass, {second.tokens} tokens left in the first bucket")
assert (passed, second.tokens) == (50, 150)
