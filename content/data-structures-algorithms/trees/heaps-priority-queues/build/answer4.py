# Exercise 4: the median of the last 101 values. Run: python3 answer4.py
import random, statistics
from step5 import IndexedHeap

class LastMedian:
    """The names are the numbers of the values. low holds -value, so that its largest is on top."""
    def __init__(self, size):
        self.size, self.count, self.low, self.high = size, 0, IndexedHeap(), IndexedHeap()

    def add(self, x):
        if self.count >= self.size:                        # the oldest one leaves, wherever it lies
            old = self.count - self.size
            (self.low if old in self.low.place else self.high).remove(old)
        if self.high.heap and x >= self.high.heap[0][0]:
            self.high.set(self.count, x)
        else:
            self.low.set(self.count, -x)
        self.count += 1
        while len(self.low.heap) > len(self.high.heap) + 1:
            x, name = self.low.pop()
            self.high.set(name, -x)
        while len(self.high.heap) > len(self.low.heap):
            x, name = self.high.pop()
            self.low.set(name, -x)
        low, high = -self.low.heap[0][0], self.high.heap[0][0] if self.high.heap else None
        return low if len(self.low.heap) > len(self.high.heap) else (low + high) / 2

rng, last, seen = random.Random(4), LastMedian(101), []
for _ in range(5000):
    seen.append(rng.randrange(-300, 300))
    assert last.add(seen[-1]) == statistics.median(seen[-101:])
print("5,000 values, the median of the last 101 was always right:", last.add(7))
