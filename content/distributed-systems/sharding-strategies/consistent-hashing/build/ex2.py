# Exercise 2: ember has twice the memory, so it gets twice the points.
from collections import Counter
from step1 import FIVE
from step3 import PointRing, MANY


class WeightRing(PointRing):
    def labels(self, server):
        count = self.count * (2 if server == "ember" else 1)
        return [server] + [f"{server}+{i:02}" for i in range(2, count + 1)]


ring = WeightRing(FIVE)
load = Counter(ring.owner(k) for k in MANY)
print(", ".join(f"{s} {load[s] / 1000:.1f}%" for s in FIVE))
print(f"by the points: ember {2 / 6:.1%}, everybody else {1 / 6:.1%}")
