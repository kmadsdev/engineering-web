# Step 1: a jar is two numbers. Run: python3 step1.py        (the carousel, in minutes)
#                                or: python3 step1.py shop   (the web shop, in seconds)
import sys

class Bucket:
    def __init__(self, rate, size, now):
        self.rate, self.size = rate, size        # tokens per unit of time, and the most that fit
        self.tokens, self.last = size, now       # the note on the lid: "6 left at 2:00"

    def take(self, n, now):
        self.tokens = min(self.size, self.tokens + (now - self.last) * self.rate)
        self.last = now
        if self.tokens < n:
            return False
        self.tokens -= n
        return True

if __name__ == "__main__":
    if sys.argv[1:] == ["shop"]:
        jar = Bucket(rate=100, size=200, now=0)
        for now, ask in (0, 350), (1, 150), (1.5, 50), (3.5, 0):
            passed = sum(jar.take(1, now) for _ in range(ask))
            jar.take(0, now)
            print(f"t = {now:3} s  {ask:3} requests: {passed:3} pass, {ask - passed:3} refused, {jar.tokens:3.0f} tokens left")
    else:
        jar = Bucket(rate=1 / 10, size=6, now=0)       # minute 0 is two o'clock
        for minute, what, n in (0, "Nell and five friends", 6), (5, "Nell again", 1), (70, "four riders", 4), \
                               (100, "the swing boat", 3):
            ok = jar.take(n, minute)
            print(f"{2 + minute // 60}:{minute % 60:02}  {what:21} {n} tokens: {'yes' if ok else 'no ':3}  on the lid: {jar.tokens:g} left")
