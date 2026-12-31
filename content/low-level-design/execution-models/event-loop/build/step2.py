# Step 2: "look in on board 31 in ten minutes". Timers in a heap, and a loop that sleeps until the next one.
# Run: python3 step2.py
import heapq
import itertools
import time
from step1 import Entry, Loop


class TimerLoop(Loop):
    def __init__(self):
        super().__init__()
        self.timers = []                      # a heap of (when, number, entry)
        self.numbers = itertools.count()

    def now(self):
        return time.monotonic()

    def sleep(self, pause):
        if pause:
            time.sleep(pause)

    def later(self, delay, job, *args):
        if not 0 <= delay < float("inf"):
            raise ValueError("a delay is a number of seconds from 0 up")
        entry = Entry(job, args)
        heapq.heappush(self.timers, (self.now() + delay, next(self.numbers), entry))
        return entry

    def alive(self):
        return bool(self.ready or self.timers)

    def collect(self):
        while self.timers and self.timers[0][2].canceled:
            heapq.heappop(self.timers)
        if self.ready:
            pause = 0                         # there's work, so only a quick look
        elif self.timers:
            pause = max(0, self.timers[0][0] - self.now())
        else:
            pause = None                      # no timer: sleep until somebody calls
        self.sleep(pause)
        now = self.now()
        while self.timers and self.timers[0][0] <= now:
            self.ready.append(heapq.heappop(self.timers)[2])


if __name__ == "__main__":
    loop = TimerLoop()
    loop.later(0.02, print, "20 ms: the bell for the break")
    loop.later(0.01, print, "10 ms: look in on board 31")
    loop.later(0.015, print, "15 ms: never seen").cancel()
    loop.soon(print, "now: board 3")
    loop.run()
