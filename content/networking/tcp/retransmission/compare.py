# How long is the worst delay of a segment, for each way to notice a loss? Virtual clock, the programs of build/.
# Run: python3 compare.py          (a segment every 20 ms)
#      python3 compare.py burst    (all twenty within a quarter of a millisecond)
import contextlib
import io
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
import step1
from step1 import play, read
from step3 import LearningSender
from step4 import CountingSender
from step5 import SackSender
from step6 import RackSender

KINDS = {"timer": LearningSender, "3 cards": CountingSender, "SACK": SackSender, "RACK+probe": RackSender}


def delay(kind, trouble):
    with contextlib.redirect_stdout(io.StringIO()):
        _, linnea, copies = play(kind, read(trouble))
    usual = {n: n * step1.GAP + step1.ONE_WAY for n in range(1, step1.TOTAL + 1)}
    return max(linnea.built[n] - usual[n] for n in usual), copies - step1.TOTAL, linnea.twice


if __name__ == "__main__":
    burst = "burst" in sys.argv[1:]
    if burst:
        step1.GAP = 0.0123                           # 1538 bytes at 1 Gbit/s
    rows = [("nothing", "0"), ("7", "7"), ("7 and 9", "7,9"), ("20, the last", "20"), ("18, 19, 20", "18,19,20"),
            ("7, and its copy", "7,7"), ("7 comes 1 ms late", "7+1") if burst else ("7 comes 70 ms late", "7+70")]
    print("lost                " + "".join(f"{k:>20}" for k in KINDS))
    for name, trouble in rows:
        cells = [delay(kind, trouble) for kind in KINDS.values()]
        print(f"{name:20}" + "".join(f"{f'{d:.0f} ms, {c} again':>20}" for d, c, _ in cells))
    assert round(delay(SackSender, "7")[0]) == (200 if burst else 260)
    assert round(delay(RackSender, "20")[0]) == (580 if not burst else 600)
