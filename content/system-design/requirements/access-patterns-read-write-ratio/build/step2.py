"""Step 2: the same drawers, sorted by maker. What does each question cost now?"""
from step1 import DRAWERS, MAKER, NAME, NAMES, Wall

def look_through(wall, column, value, only_one=False):      # the order doesn't help: label by label
    found = []
    for n in range(len(wall.ends)):
        found += [row for row in wall.page(n) if row[column] == value]
        if only_one and found: break
    return found

def by_name(wall, name):
    return wall.find(name) if wall.order == NAME else look_through(wall, NAME, name, only_one=True)

def by_maker(wall, maker):
    return wall.find(maker) if wall.order == MAKER else look_through(wall, MAKER, maker)

def pages(wall, ask, keys):                                 # pages per question, on average
    before = wall.opened
    for key in keys: ask(wall, key)
    return (wall.opened - before) / len(keys)

MAKERS = sorted({maker for _, maker in DRAWERS})
if __name__ == "__main__":
    print("pages per question   one medicine   all of one maker")
    for title, order in (("wall by name", NAME), ("wall by maker", MAKER)):
        wall = Wall(DRAWERS, order)
        print(f"{title:20}{pages(wall, by_name, NAMES):13.1f}{pages(wall, by_maker, MAKERS):19.1f}")
