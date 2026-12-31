# Which arrows and which empty cells does a set of tests walk?
# Run: python3 coverage.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step2 import ARROWS, EVENTS, STATES, answer

TESTS = {"sold":              "pay confirmed pack hand_over deliver",
         "card declined":     "pay declined pay confirmed",
         "changed their mind": "pay confirmed cancel"}

def walked(tests):
    pairs = set()
    for row in tests:
        state = "placed"
        for event in row.split():
            pairs.add((state, event)); state, _ = answer(state, event)
    return pairs

def ways():
    """The shortest row of events to each state."""
    way, todo = {"placed": []}, ["placed"]
    for here in todo:
        for (a, event), b in ARROWS.items():
            if a == here and b not in way: way[b] = way[a] + [event]; todo.append(b)
    return way

if __name__ == "__main__":
    pairs = walked(TESTS.values())
    print(f"{len(TESTS)} tests by hand: {len(pairs & set(ARROWS))} of {len(ARROWS)} arrows, {len(pairs - set(ARROWS))} of {len(STATES) * len(EVENTS) - len(ARROWS)} empty cells")
    print("never walked:", ", ".join(f"{a} {e}" for a, e in ARROWS if (a, e) not in pairs))
    made = [" ".join(ways()[s] + [e]) for s in STATES for e in EVENTS]
    pairs = walked(made)
    print(f"{len(made)} tests by the program: {len(pairs & set(ARROWS))} of {len(ARROWS)} arrows, {len(pairs - set(ARROWS))} of 52 empty cells")
    print("the longest:", max(made, key=lambda t: len(t.split())))
