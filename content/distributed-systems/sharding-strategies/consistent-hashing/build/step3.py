# Step 3: collecting points. Each server gets many places on the circle instead of one.
from collections import Counter
from step1 import FOUR, FIVE
from step2 import Ring, moved

MANY = [f"farm:{n}" for n in range(1, 100_001)]


class PointRing(Ring):
    def __init__(self, servers, points=160):
        self.count = points
        super().__init__(servers)

    def labels(self, server):
        return [server] + [f"{server}+{i:02}" for i in range(2, self.count + 1)]


if __name__ == "__main__":
    print("points  " + "  ".join(f"{s:>6}" for s in FIVE) + "  fullest  moved by ember")
    for points in (1, 3, 10, 160, 1000):
        four, five = PointRing(FOUR, points), PointRing(FIVE, points)
        load = Counter(five.owner(k) for k in MANY)
        row = "  ".join(f"{load[s] / 1000:5.1f}%" for s in FIVE)
        gone = len(moved(MANY, four, five)) / len(MANY)
        print(f"{points:6}  {row}  {max(load.values()) / 20_000:6.2f}x  {gone:13.1%}")
