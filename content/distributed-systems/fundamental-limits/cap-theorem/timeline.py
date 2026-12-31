# The 43 seconds, copy by copy. Seats sold on Sunday's crossing, as each server has it. Run: python3 timeline.py
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0] + "/build" if "/" in __file__ else "build")
from step2 import SEATS, SOLD, STORY

ZONES = {"harbor": ["S1", "S2"], "post office": ["S5"], "island": ["S3", "S4"]}
SIDES = [["S1", "S2", "S5"], ["S3", "S4"]]
WHERE = {"Maren": 0, "Tadeo": 1}


def play(always):
    copy = {s: SOLD for side in SIDES for s in side}
    rows = [(0, "the line to the island breaks", "", dict(copy))]
    for t, office, who in STORY:
        side = SIDES[WHERE[office]]
        ok = always or len(side) > len(copy) / 2
        if ok and copy[side[0]] < SEATS:
            for s in side:
                copy[s] += 1
            answer = f"seat {copy[side[0]]}"
        else:
            answer = "error"
        rows.append((t, f"{who} at {office}'s", answer, dict(copy)))
    end = max(copy.values()) if not always else SOLD + sum(copy[side[0]] - SOLD for side in SIDES)
    rows.append((43, "the line is back, copies compare", "", {s: end for s in copy}))
    return rows


if __name__ == "__main__":
    order = ["S1", "S2", "S5", "S3", "S4"]
    for name, always in (("one truth: only a majority answers", False), ("always answer, every ticket is a row", True)):
        print(name)
        print("   t  event                              answer   " + "  ".join(order))
        for t, event, answer, copy in play(always):
            print(f"{t:3} s  {event:34} {answer:8} " + "  ".join(f"{copy[s]}" for s in order))
        print()
    assert play(False)[-1][3]["S3"] == 40 and play(True)[-1][3]["S3"] == 42
