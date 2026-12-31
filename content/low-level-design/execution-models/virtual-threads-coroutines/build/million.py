# Boxes for many readers at once, on the real clock. Run: python3 million.py 100000
import heapq
import resource
import sys
import time


def reader(page):
    yield 1.0                                   # waits for a second
    done.append(page)


done = []
n = int(sys.argv[1]) if sys.argv[1:] and sys.argv[1].isascii() and sys.argv[1].isdigit() else 100000
unit = 1 if sys.platform == "darwin" else 1024  # macOS counts bytes here, Linux KiB
before = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * unit
t0 = time.monotonic()
shelf = []
for page in range(n):
    task = reader(page)
    heapq.heappush(shelf, (time.monotonic() + next(task), page, task))
t1 = time.monotonic()
box = (resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * unit - before) / max(n, 1)
while shelf:
    when, page, task = heapq.heappop(shelf)
    time.sleep(max(0, when - time.monotonic()))
    next(task, None)
assert len(done) == n and done == sorted(done)
print("%s readers, each waits 1 s: all through after %.1f s" % (format(n, ","), time.monotonic() - t0))
print("writing the boxes took %.2f s, one box with its place on the shelf %d bytes" % (t1 - t0, box))
