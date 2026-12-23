"""Answers to the exercises. python3 answers.py 1 | 2 | 3 | 4"""
import sys
from step1 import DRAWERS, MAKER, NAME, NAMES, Wall
from step2 import by_maker, by_name, pages, MAKERS
from step4 import customers, favorites

if sys.argv[1] == "1":                                      # a list by complaint
    good_for = {name: "cough" if i % 50 == 7 else "other" for i, name in enumerate(NAMES)}
    wall = Wall(DRAWERS, NAME)
    by_complaint = Wall([(good_for[name], name) for name in NAMES], 0, per_page=60)
    names = [name for _, name in by_complaint.find("cough")]
    rows = [wall.find(name)[0] for name in names]
    print(len(rows), "medicines | list:", by_complaint.opened, "page, wall:", wall.opened, "pages")
if sys.argv[1] == "2":                                      # how many deliveries a day turn the decision?
    cost = {o: (pages(Wall(DRAWERS, o), by_name, NAMES), d) for o, d in ((NAME, 30), (MAKER, 2))}
    even = 120 * (cost[MAKER][0] - cost[NAME][0]) / (30 - 2)
    assert abs(120 * 1 + 30 * even - (120 * 15.5 + 2 * even)) < 1e-6
    print(f"both walls cost the same at {even:.1f} deliveries a day")
if sys.argv[1] == "3":                                      # a notebook by maker for the wall by name
    wall = Wall(DRAWERS, NAME)
    where = {row[NAME]: n for n in range(len(wall.ends)) for row in wall.page(n)}
    notebook = Wall([(maker, name) for name, maker in DRAWERS], 0, per_page=60)
    for maker in MAKERS: notebook.find(maker)
    spots = [len({where[name] for name, m in DRAWERS if m == maker}) for maker in MAKERS]
    print(f"notebook {notebook.opened / 20:.1f} pages, then {sum(spots) / 20:.1f} different pages of the wall. Without it: 30")
if sys.argv[1] == "4":                                      # how large must the tray be?
    for n in (10, 30, 60, 120, 300):
        tray = favorites(n)
        hits = sum(name in tray for name in customers(100_000, seed=5)) / 100_000
        ideal = sum(r ** -0.9 for r in range(1, n + 1)) / sum(r ** -0.9 for r in range(1, 601))
        print(f"tray of {n:3}: {hits:5.1%} of the customers, with perfect knowledge {ideal:5.1%}")
    def answered(n): tray = favorites(n); return sum(name in tray for name in customers(100_000, seed=5)) / 100_000
    print("88 % need a tray of", next(n for n in range(300, 601, 10) if answered(n) >= 0.88), "medicines")
