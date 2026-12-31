"""Break it: leave out one arrow, then cook with one pair of hands and with eight. Run: python3 break.py"""
from itertools import combinations
from step1 import ARROWS, MINUTES, before
from step4 import cook

MISSING = ("batter", "pancakes")

def spoiled(arrows, cooks):
    """Plays the kitchen with too few arrows, and asks at each start whether everything REALLY needed was there."""
    end, log = cook(MINUTES, arrows, cooks, by_list=True)
    finished = {step: stop for _, stop, _, step in log}
    needs = before(MINUTES, ARROWS)
    return end, [f"{step} started at minute {start}, {n} is ready at {finished[n]}"
                 for start, _, _, step in log for n in needs[step] if finished[n] > start]

if __name__ == "__main__":
    left = [a for a in ARROWS if a != MISSING]
    for cooks in (1, 2, 3, 8):
        end, faults = spoiled(left, cooks)
        print(f"{cooks} at work, {end} minutes: {faults[0] if faults else 'no fault to be seen'}")
    print()
    for cooks in (1, 2, 3, 8):
        seen = sum(bool(spoiled([a for a in ARROWS if a != gone], cooks)[1]) for gone in ARROWS)
        print(f"{cooks} at work notice {seen} of {len(ARROWS)} missing arrows")
