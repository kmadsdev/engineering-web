"""Step 4: a whole day. 120 customers with a few favorites, one delivery, and a tray on the counter."""
import random
from collections import Counter
from step1 import DRAWERS, MAKER, NAME, NAMES, Wall
from step2 import by_maker, by_name
from step3 import WallWithNotebook, by_notebook

def customers(n, s=0.9, seed=1):                            # Zipf: place r is asked for 1 / r^s times as often as place 1
    places = random.Random(0).sample(NAMES, 600)            # who is on place 1, 2, 3 ... stays the same all year
    return random.Random(seed).choices(places, [1 / r ** s for r in range(1, 601)], k=n)

def deliver(wall, maker):                                   # fill the 30 drawers of one maker
    if wall.order == MAKER: by_maker(wall, maker)
    else:                                                   # each box has its name on it
        for name, m in DRAWERS:
            if m == maker: by_name(wall, name)

def favorites(n):                                          # the n medicines that last month's 3,000 customers wanted most
    return {name for name, _ in Counter(customers(3000, seed=1000)).most_common(n)}

def day(wall, ask, tray=()):
    for name in customers(120):
        if name not in tray: ask(wall, name)                # what lies on the tray needs no page
    asked = wall.opened
    deliver(wall, "maker07")
    return asked, wall.opened - asked

if __name__ == "__main__":
    print("pages opened in a day      120 customers   1 delivery    all")
    for title, wall, ask, tray in (("wall by name", Wall(DRAWERS, NAME), by_name, ()), ("wall by maker", Wall(DRAWERS, MAKER), by_name, ()),
                                   ("... with a notebook", WallWithNotebook(DRAWERS, MAKER), by_notebook, ()),
                                   ("... and a tray of 30", WallWithNotebook(DRAWERS, MAKER), by_notebook, favorites(30))):
        a, d = day(wall, ask, tray)
        print(f"{title:25}{a:15,}{d:13}{a + d:7,}")
