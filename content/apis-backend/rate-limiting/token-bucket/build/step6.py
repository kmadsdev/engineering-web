# Step 6: break the clock. Run: python3 step6.py          (after 1 s somebody sets it back by 5 s)
#                          or: python3 step6.py guarded  (the same with one more line)
import sys
from step1 import Bucket

class GuardedBucket(Bucket):
    def take(self, n, now):
        self.last = min(self.last, now)          # a note from the future counts as written now
        return super().take(n, now)

guarded = sys.argv[1:] == ["guarded"]
jar = (GuardedBucket if guarded else Bucket)(rate=100, size=200, now=1000)
refused = 0
for tick in range(17):                           # 50 requests every half second: exactly the rate
    true = tick / 2
    clock = 1000 + true - (5 if true >= 1 else 0)
    passed = sum(jar.take(1, clock) for _ in range(50))
    refused += 50 - passed
    if tick in (1, 2, 3, 10, 11, 16):
        print(f"t = {true} s  clock {clock:6}  {passed:2} of 50 pass, {jar.tokens:4.0f} tokens left")
print(f"refused in all: {refused}")
assert (refused == 0) == guarded
