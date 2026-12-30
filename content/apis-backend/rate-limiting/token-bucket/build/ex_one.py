# Exercise 3: the same bucket with one number, in whole nanoseconds. Run: python3 ex_one.py
import random
PRICE, SAVED = 10_000_000, 2_000_000_000                           # 10 ms per token, 2 s of saved time

class OneNumber:
    def __init__(self, now): self.empty_at = now - SAVED
    def take(self, n, now):
        base = max(self.empty_at, now - SAVED)                     # never more than 2 s saved
        if base + n * PRICE > now: return False
        self.empty_at = base + n * PRICE
        return True

class TwoNumbers:
    def __init__(self, now): self.saved, self.last = SAVED, now
    def take(self, n, now):
        self.saved, self.last = min(SAVED, self.saved + now - self.last), now
        if self.saved < n * PRICE: return False
        self.saved -= n * PRICE
        return True

random.seed(53)
now, a, b, passed = 0, OneNumber(0), TwoNumbers(0), 0
for _ in range(200_000):
    now += random.choice([0, 0, 1_000_000, 7_654_321, 30_000_000]) if random.random() < 0.999 else 3_000_000_000
    n = random.choice([1, 1, 1, 10])
    x, y = a.take(n, now), b.take(n, now)
    assert x == y
    passed += x
print(f"200,000 random questions, {passed:,} times yes, and never a different answer")
