# Step 5: three copies. Walk on until three different servers in three different zones are found.
import bisect
from collections import Counter
from step1 import FIVE
from step2 import place
from step3 import PointRing

ZONE = {"agnes": "north", "ember": "north", "birch": "south", "cobalt": "south", "dahlia": "west"}


class CopyRing(PointRing):
    def walk(self, key):
        i = bisect.bisect_left(self.places, place(key))
        for step in range(len(self.points)):
            yield self.points[(i + step) % len(self.points)][1]

    def owners(self, key, copies=3, zones=False):
        found, steps = [], 0
        for server in self.walk(key):
            steps += 1
            same = server in found or (zones and ZONE[server] in {ZONE[s] for s in found})
            if not same:
                found.append(server)
            if len(found) == copies:
                break
        return found, steps


if __name__ == "__main__":
    ring = CopyRing(FIVE)
    walk = ring.walk("farm:7")
    print("next 8 points: ", " ".join(next(walk) for _ in range(8)))
    for title, zones in (("3 servers", False), ("3 servers in 3 zones", True)):
        found, steps = ring.owners("farm:7", zones=zones)
        print(f"{title}: {', '.join(found)} after {steps} points")
    for title, zones in (("3 servers", False), ("3 zones", True)):
        copies = Counter(s for n in range(1, 10_001) for s in ring.owners(f"farm:{n}", zones=zones)[0])
        print(f"{title}: part of all cards on each server:", ", ".join(f"{s} {copies[s] / 100:.0f}%" for s in FIVE))
    naive = sum(len(set(s for s, _ in zip(ring.walk(f"farm:{n}"), range(3)))) < 3 for n in range(1, 10_001))
    print(f"the next 3 points belong to fewer than 3 servers: {naive / 100:.1f} % of the farms")
