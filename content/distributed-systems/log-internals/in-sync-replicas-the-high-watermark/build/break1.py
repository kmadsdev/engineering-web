# Break it: minimum 1, and Ragnar's book falls into the harbor. How many buyers hold a slip for a line that no book has?
from step3 import both_stop

for minimum in (1, 2):
    p, slips, alone = both_stop(minimum)
    thora, isidor = p.followers
    best = max(p.followers, key=lambda clerk: clerk.end())
    lost = slips - (best.end() - 1)
    print(f"minimum {minimum}: {slips} slips, the best book left is {best.name}'s with {best.end() - 1} lines, "
          f"{lost} slips are worth nothing, {p.refused} lots were refused")
    if minimum == 2:
        assert lost == 0
