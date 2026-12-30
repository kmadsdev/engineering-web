# Exercise 1: how long until 1,000 requests are through? Run: python3 ex_wait.py
from step1 import Bucket
jar, left, ms = Bucket(rate=100, size=200, now=0), 1000, 0
while True:
    while left and jar.take(1, ms / 1000 + 1e-9): left -= 1        # the billionth hides the rounding of 0.01
    if not left: break
    ms += 10
print(f"the last one passes after {ms / 1000} s")
assert ms / 1000 == (1000 - 200) / 100
