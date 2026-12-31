# The k largest of a stream, and the median. Run: python3 streams.py
import heapq, random, statistics

def largest(k, stream):
    best, changes = [], 0                                  # the smallest of the best lies on top: the one to beat
    for x in stream:
        if len(best) < k:
            heapq.heappush(best, x)
        elif x > best[0]:
            heapq.heapreplace(best, x)
            changes += 1
    return sorted(best, reverse=True), changes

class Median:
    def __init__(self):
        self.low, self.high = [], []                       # low holds negative numbers: its largest is on top
    def add(self, x):
        heapq.heappush(self.low, -heapq.heappushpop(self.high, x))
        if len(self.low) > len(self.high) + 1:
            heapq.heappush(self.high, -heapq.heappop(self.low))
    def value(self):
        if not self.low:
            raise ValueError("no values yet")
        return -self.low[0] if len(self.low) > len(self.high) else (self.high[0] - self.low[0]) / 2

if __name__ == "__main__":
    rng = random.Random(22)
    million = [rng.randrange(10**9) for _ in range(1_000_000)]
    ten, changes = largest(10, million)
    assert ten == sorted(million, reverse=True)[:10]
    print(f"10 largest of 1,000,000: the heap of 10 changed {changes} times after the first ten")
    changed = [largest(10, rng.sample(range(10**9), 100_000))[1] for _ in range(50)]
    print(f"of 100,000, mean of 50 streams: {statistics.mean(changed):.0f} times")
    rising, up = largest(10, range(100_000))
    print(f"of 100,000 that only rise: {up:,} times")
    m, seen = Median(), []
    for x in [20, 50, 35, 245, 75, 160, 45]:
        m.add(x)
        seen.append(x)
        print(f"after {x:3}: median {m.value():5}   low {sorted(-v for v in m.low)}  high {sorted(m.high)}")
    for _ in range(3000):
        x = rng.randrange(-50, 50)
        m.add(x)
        seen.append(x)
        assert m.value() == statistics.median(seen)
    print("3,000 more: always the same as statistics.median")
