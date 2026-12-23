"""Break it, twice. python3 break.py forgotten | cough"""
import sys
from step1 import DRAWERS, MAKER, NAME
from step2 import look_through
from step3 import WallWithNotebook, by_notebook

if sys.argv[1] == "forgotten":                              # a new medicine: on the wall, but not in the notebook
    new = ("zoprolan", "maker07")
    wall = WallWithNotebook(DRAWERS + [new], MAKER)
    old = WallWithNotebook(DRAWERS, MAKER)
    wall.notebook = old.notebook                            # the second write never happened
    print("notebook says:", by_notebook(wall, "zoprolan") or "we don't have it")
    print("the wall says:", look_through(wall, NAME, "zoprolan"))
    wrong = sum(by_notebook(wall, name) == [] for name, _ in DRAWERS)
    print("older medicines that the notebook can't find any more:", wrong)
if sys.argv[1] == "cough":                                  # a question for which nothing is sorted
    good_for = {name: "cough" if i % 50 == 7 else "other" for i, (name, _) in enumerate(DRAWERS)}
    wall = WallWithNotebook(DRAWERS, MAKER); wall.opened = 0
    found = [name for n in range(len(wall.ends)) for name, _ in wall.page(n) if good_for[name] == "cough"]
    print(len(found), "medicines for a cough | pages opened:", wall.opened, "of", len(wall.ends))
