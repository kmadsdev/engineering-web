"""Exercise 3: which arrows say nothing new? Run: python3 ex3.py"""
from step1 import ARROWS
from step3 import behind, order

def spare(arrows):
    """An arrow is spare if its end can also be reached without it."""
    steps = {s for a in arrows for s in a}
    if len(order(steps, arrows)) < len(steps):
        raise ValueError("only without circles")
    return [a for a in arrows if a[1] in behind(a[0], [b for b in arrows if b != a])]

if __name__ == "__main__":
    print("on the tiles:", spare(ARROWS))
    print("with two more:", spare(ARROWS + [("batter", "serve"), ("milk", "pancakes")]))
