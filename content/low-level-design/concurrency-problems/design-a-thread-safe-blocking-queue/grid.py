"""One bell: which numbers of cooks, guests and places can end in the sleep of all?
Run: python3 grid.py           1 to 4 cooks, 1 to 4 guests, 1 to 3 places, and the shortest way there
     python3 grid.py 16        the smallest party that can fall asleep at a belt with 16 places"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).with_name("build")))
from step3 import explore

def hangs(cooks, guests, places, longest=False):
    """The same search without names. longest=True: a ring always wakes whoever has slept longest."""
    line = [(0, "")]; seen = set(line)                       # plates on the belt, sleepers in the order in which they fell asleep
    for plates, asleep in line:
        if len(asleep) == cooks + guests: return True
        for kind, people, limit, change in (("c", cooks, places, 1), ("g", guests, 0, -1)):
            if asleep.count(kind) == people: continue
            if plates == limit: after = [(plates, asleep + kind)]
            elif not asleep: after = [(plates + change, "")]
            else: after = [(plates + change, asleep[:i] + asleep[i + 1:]) for i in ([0] if longest else range(len(asleep)))]
            if not longest: after = [(p, "".join(sorted(a))) for p, a in after]
            for state in after:
                if state not in seen: seen.add(state); line.append(state)
    return False

if len(sys.argv) > 1:
    places, party = int(sys.argv[1]), 2
    while not any(hangs(cooks, party - cooks, places) for cooks in range(1, party)): party += 1
    print(f"{places} places, one bell: safe with up to {party - 1} people, {party} can all fall asleep")
    sys.exit()

print("one bell: steps until everybody can be asleep, - = never")
print("places  cooks   1 guest  2 guests  3 guests  4 guests")
sleepy = set()
for places in (1, 2, 3):
    for cooks in range(1, 5):
        row = []
        for guests in range(1, 5):
            way, _ = explore(cooks, guests, places, 1)
            assert (way is not None) == hangs(cooks, guests, places) == hangs(cooks, guests, places, longest=True)
            assert explore(cooks, guests, places, 2)[0] is None
            if way: sleepy.add((places, cooks + guests))
            row.append(f"{len(way) if way else '-':>8}")
        print(f"{places:6} {cooks:6} " + "  ".join(row))
KUPPE = {(1, 3), (1, 4), (1, 5), (1, 6), (1, 7), (1, 8), (2, 5), (2, 6), (2, 7), (2, 8), (3, 7), (3, 8)}      # typed from his README, step v08
assert sleepy == KUPPE
print("two bells: never, in all 48. The 12 pairs (places, people) that can hang are those of Kuppe's list.")
