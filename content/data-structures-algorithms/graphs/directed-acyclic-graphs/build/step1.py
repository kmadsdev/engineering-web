"""Step 1: do whatever can be done now, until nothing is left. Run: python3 step1.py"""

MINUTES = {"milk": 2, "batter": 4, "pancakes": 6, "dishes": 5,
           "table": 5, "cocoa": 4, "juice": 6, "serve": 2}
ARROWS = [("milk", "batter"), ("batter", "pancakes"), ("pancakes", "serve"),
          ("dishes", "table"), ("table", "serve"), ("milk", "cocoa"),
          ("dishes", "cocoa"), ("cocoa", "serve"), ("juice", "serve")]

def before(steps, arrows):
    """For each step: the steps that have to be finished first."""
    needs = {step: [] for step in steps}
    for first, then in arrows:
        needs[then].append(first)
    return needs

def order(steps, arrows):
    needs, done = before(steps, arrows), []
    while True:
        ready = [s for s in steps if s not in done and all(n in done for n in needs[s])]
        if not ready:
            return done
        done.append(ready[0])

if __name__ == "__main__":
    print(" -> ".join(order(MINUTES, ARROWS)))
    print("alone:", sum(MINUTES.values()), "minutes")
