"""Step 5: a second limit. One belongs to a try, the other one to the whole visit."""
from functools import partial

from step2 import limit
from step3 import LAYERS, ORDER
from step4 import report, survey

SIX = dict(LAYERS, total=partial(limit, ms=2000))

if __name__ == "__main__":
    found = survey(ORDER + ("total",), SIX)
    report(found)
    for order, kept in found.items():
        if all(kept.values()):
            print(" > ".join(order))
