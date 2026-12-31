# A server sets a timer of 30 s for each request and cancels it when the answer comes.
# One more timer, a heartbeat every second, always lies in front of them. Run: python3 canceled.py
import sys
sys.path.insert(0, "build")
from step4 import Timers

RATE, WORK, LIMIT = 1000, 50, 30_000                       # requests per second, ms of work, ms of time limit

def run(clean, seconds=60):
    """The largest number of entries in each second."""
    timers, open_, peak = Timers(clean), [], []
    for now in range(seconds * 1000):                      # 1,000 a second = one each millisecond
        if now % 1000 == 0:
            timers.add(now + 1000, "heartbeat")
            peak.append(0)
        while (fired := timers.due(now)) is not None:
            assert fired[1] == "heartbeat"                 # no request takes 30 s
        open_.append(timers.add(now + LIMIT, now))
        if len(open_) > WORK:
            timers.cancel(open_.pop(0))
        peak[-1] = max(peak[-1], len(timers.heap))
    return peak

if __name__ == "__main__":
    left, cleaned = run(False), run(True)
    print("second   entries left in   cleaned when over half are canceled")
    for s in (1, 5, 10, 20, 30, 31, 60):
        print(f"{s:6} {left[s - 1]:17,} {cleaned[s - 1]:37,}")
    assert max(left) <= RATE * LIMIT // 1000 + WORK + 2 and max(cleaned) <= 102
    print("curve", *left)
