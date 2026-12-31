# Packet 40 of 420 is lost: what the phone holds back and what its program has, at chosen moments.
# Run: python3 slowrun.py
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step1 import PICTURES, hand_out, picture
from step2 import DESIGNS, arrivals

MOMENTS = [119.5, 120.0, 121.5, 129.0, 221.5, 310.0, 321.5, 329.0]


def state(design, t, lost=(40,)):
    """Packets held back, packets the program has, complete pictures."""
    connection, line = DESIGNS[design]
    arrived = arrivals(set(lost), connection)
    handed = hand_out(arrived, line)
    has = [n for n in handed if handed[n] <= t]
    held = sum(arrived[n] <= t < handed[n] for n in handed)
    return held, len(has), sum(sum(picture(n) == p for n in has) == 70 for p in range(1, PICTURES + 1))


if __name__ == "__main__":
    print("            one connection           six connections          streams")
    print("            held   given  pictures   held   given  pictures   held   given  pictures")
    for t in MOMENTS:
        print(f"{t:6.1f} ms", "".join("{:7}{:8}{:8}  ".format(*state(d, t)) for d in DESIGNS))
    assert state("one connection", 310)[0] == 420 - 40 and state("streams", 310)[0] == 70 - 7
