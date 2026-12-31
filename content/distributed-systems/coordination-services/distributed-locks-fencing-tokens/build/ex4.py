# Exercise 4: a worker hangs in an endless loop, and its helper thread goes on extending the lock.
# Run: python3 ex4.py            extends always
#      python3 ex4.py progress   extends only if the work has moved
import sys


def play(progress_only):
    lease, every, end, seen = 10, 3, 10, 0
    done = lambda t: min(t, 7)                      # files finished after t seconds. It hangs at 7
    for now in range(every, 3601, every):
        if now >= end:
            return f"free again after {end} s"
        if not progress_only or done(now) > seen:
            seen, end = done(now), now + lease
    return "still locked after an hour"


print(play("progress" in sys.argv[1:]))
