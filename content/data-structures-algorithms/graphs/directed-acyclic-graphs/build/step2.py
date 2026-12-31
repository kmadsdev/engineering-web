"""Step 2: say who is in the circle and who only waits behind it. Run: python3 step2.py"""
from step1 import ARROWS, MINUTES, before, order

DRAGAN = ("table", "pancakes")            # pancakes should come hot to a laid table
APOLLINE = ("pancakes", "dishes")         # wash up once, together with the pan

def circle(steps, arrows):
    """None, or the steps of one circle in the direction of the arrows."""
    done, needs = order(steps, arrows), before(steps, arrows)
    stuck = [s for s in steps if s not in done]
    if not stuck:
        return None
    way = [stuck[0]]
    while way.count(way[-1]) < 2:         # go back to somebody who is stuck too, until one comes twice
        way.append(next(n for n in needs[way[-1]] if n in stuck))
    return way[way.index(way[-1]):][::-1]

if __name__ == "__main__":
    for name, new in (("Dragan's arrow", [DRAGAN]), ("Apolline's arrow", [APOLLINE]),
                      ("both arrows", [DRAGAN, APOLLINE])):
        done = order(MINUTES, ARROWS + new)
        print(f"{name}: {len(done)} of {len(MINUTES)} steps can be done")
        if len(done) < len(MINUTES):
            print("  circle:", " -> ".join(circle(MINUTES, ARROWS + new)))
            print("  never done:", ", ".join(s for s in MINUTES if s not in done))
