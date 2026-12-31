# Step 6: bounded loads. A server that has 1.25 times the average sends the request on to the next one.
import math
import random
import sys
from collections import Counter
from step1 import FIVE
from step5 import CopyRing


def spread(ring, requests, factor):
    open_now, where = Counter(), Counter()
    servers = len({s for _, s in ring.points})
    for m, key in enumerate(requests, 1):
        limit = math.ceil(factor * m / servers) if factor else m      # m counts this request too
        server = next(s for s in ring.walk(key) if open_now[s] < limit)
        open_now[server] += 1
        if key == "farm:7":
            where[server] += 1
    return open_now, where


if __name__ == "__main__":
    hot = float(sys.argv[1]) if len(sys.argv) > 1 else 0.10
    dice = random.Random(7)
    requests = ["farm:7" if dice.random() < hot else f"farm:{dice.randint(1, 1_000_000)}" for _ in range(10_000)]
    ring = CopyRing(FIVE)
    print(f"farm:7 gets {hot:.0%} of 10,000 open requests, the average is 2,000 per server")
    print("limit  " + "  ".join(f"{s:>6}" for s in FIVE) + "   farm:7 is served by")
    for factor in (None, 2.0, 1.25, 1.05):
        load, where = spread(ring, requests, factor)
        text = ", ".join(f"{s} {n}" for s, n in where.most_common())
        print(f"{factor or 'none':>5}  " + "  ".join(f"{load[s]:6,}" for s in FIVE) + f"   {text}")
