# Exercise 4: a store that forgets quiet customers too early. Run: python3 ex_forget.py
from step1 import Bucket

def attack(forget_after):
    """Empties the bucket, waits just long enough to be forgotten, and comes back. 60 seconds long."""
    jar, now, passed = None, 0.0, 0
    while now < 60:
        if jar is None or now - jar.last >= forget_after: jar = Bucket(100, 200, now)
        while jar.take(1, now): passed += 1
        now += forget_after
    return passed

for seconds in 0.5, 1, 2, 4:
    print(f"forgotten after {seconds:3} s: {attack(seconds):6} requests in 60 s")
print(f"allowed in 60 s:        {200 + 100 * 60:6}")
assert attack(2) <= 200 + 100 * 60 < attack(1)
