# Step 3: one at a time. Run: python3 step3.py
import threading, time
from step2 import SlowBucket, crowd

class LockedBucket(SlowBucket):
    def __init__(self, *args, **kw):
        super().__init__(*args, **kw)
        self.lock = threading.Lock()

    def take(self, n, now):
        with self.lock:                          # read, compute and write belong to one helper
            return super().take(n, now)

if __name__ == "__main__":
    jar = LockedBucket(rate=100, size=200, now=0)
    jar.tokens = 1
    jar.pause = lambda: time.sleep(0.01)         # 10 ms in which the others could come in
    print(f"1 token, 8 helpers: {crowd(jar, 8, 1)} request passes, and the lid says {jar.tokens} left")
    jar = LockedBucket(rate=100, size=200, now=0)
    passed = crowd(jar, 8, 50)
    print(f"200 tokens, 8 helpers with 50 requests each: {passed} of 400 pass")
    assert passed == 200
