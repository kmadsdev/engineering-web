# Step 2: break it. Eight helpers read the same lid before one of them writes. Run: python3 step2.py
import threading
from step1 import Bucket

class SlowBucket(Bucket):
    pause = staticmethod(lambda: None)           # what happens between reading and writing

    def take(self, n, now):
        tokens = min(self.size, self.tokens + (now - self.last) * self.rate)     # read
        self.pause()
        if tokens < n:
            return False
        self.tokens, self.last = tokens - n, now                                 # write
        return True

def crowd(bucket, helpers, requests_each):
    """All helpers at once, and the clock stands still. Returns how many requests passed."""
    passed = []
    def work():
        for _ in range(requests_each):
            passed.append(bucket.take(1, 0))
    threads = [threading.Thread(target=work, daemon=True) for _ in range(helpers)]
    for t in threads: t.start()
    for t in threads: t.join(30)
    return sum(passed)

if __name__ == "__main__":
    jar = SlowBucket(rate=100, size=200, now=0)
    jar.tokens = 1                                                               # "1 left"
    jar.pause = threading.Barrier(8, timeout=10).wait                            # wait until all eight have read
    print(f"1 token, 8 helpers: {crowd(jar, 8, 1)} requests pass, and the lid says {jar.tokens} left")
