# Step 4: Cobalt burns down. Who gets its farms?
from collections import Counter
from step1 import FIVE
from step2 import Ring
from step3 import PointRing, MANY

REST = [s for s in FIVE if s != "cobalt"]

if __name__ == "__main__":
    for title, before, after in (("1 point each", Ring(FIVE), Ring(REST)),
                                 ("160 points each", PointRing(FIVE), PointRing(REST))):
        lost = [k for k in MANY if before.owner(k) == "cobalt"]
        heirs = Counter(after.owner(k) for k in lost)
        others = sum(before.owner(k) != after.owner(k) for k in MANY) - len(lost)
        print(f"{title}: cobalt had {len(lost):,} of 100,000")
        for s in REST:
            print(f"  {s:7} takes {heirs[s]:6,}")
        print(f"  farms of other dairies that move: {others}")
