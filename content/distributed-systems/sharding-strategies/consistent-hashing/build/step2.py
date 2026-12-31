# Step 2: the ring. Dairies and farms get a place on the same circle, and each farm takes the next dairy.
import bisect
import hashlib
from step1 import FOUR, FIVE

CIRCLE = 2 ** 64
FARMS = [f"farm:{n}" for n in range(1, 13)]


def place(name):
    return int.from_bytes(hashlib.sha256(name.encode()).digest()[:8], "big")


class Ring:
    def __init__(self, servers):
        self.points = sorted((place(label), s) for s in servers for label in self.labels(s))
        self.places = [p for p, s in self.points]

    def labels(self, server):
        return [server]                                   # one point per server, for now

    def owner(self, key):
        i = bisect.bisect_left(self.places, place(key))   # the first point at or after the key
        return self.points[i % len(self.points)][1]       # behind the last point comes the first


def moved(keys, before, after):
    return [k for k in keys if before.owner(k) != after.owner(k)]


if __name__ == "__main__":
    four, five = Ring(FOUR), Ring(FIVE)
    for key in sorted(FARMS + FIVE, key=place):
        who = "a dairy" if key in FIVE else f"{four.owner(key):7} {five.owner(key):7}"
        print(f"{place(key):016x}  {place(key) / CIRCLE * 12:5.2f} o'clock  {key:8} {who}")
    print("moved:", ", ".join(moved(FARMS, four, five)))
    many = [f"farm:{n}" for n in range(1, 100_001)]
    print(f"moved of 100,000: {len(moved(many, four, five)) / 1000:.1f} %")
