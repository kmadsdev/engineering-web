# Step 4: Greta corrects her clock. It runs faster for a while, and no second is skipped or shown twice.
import time
from step2 import ask, serve

class Clock:                                          # a clock in software, on top of the computer's own
    def __init__(self):
        self.shown, self.last, self.to_gain = time.time(), time.monotonic(), 0.0
    def now(self):
        tick = time.monotonic()
        passed, self.last = tick - self.last, tick
        extra = min(passed * 0.5, self.to_gain)       # half a second more per second. chrony adds at most 0.083, ntpd 0.0005
        self.to_gain -= extra
        self.shown += passed + extra
        return self.shown

def behind(clock): return time.time() + 1.0 - clock.now()   # only we can see this, the client can't

if __name__ == "__main__":
    town, greta = serve(ahead=1.0, up=0.9, there=0.1, down=0.3), Clock()
    offset, _ = ask(town, greta.now)
    print(f"measured: {offset:.1f} s behind. In truth: {behind(greta):.2f} s")
    greta.now()
    greta.to_gain, start = offset, time.monotonic()
    for part in range(1, 6):
        time.sleep(max(0, start + part * 0.52 - time.monotonic()))
        print(f"  after {part * 0.52:.2f} s she is still {behind(greta):5.1f} s behind in truth")
    offset, _ = ask(town, greta.now)
    print(f"measured again: {abs(offset):.1f} s. In truth the clock is {-behind(greta):.1f} s ahead")
