# Four wishes, once as a family tree and once as parts. Counts what each wish costs.
#   python3 wishes.py          after each wish
#   python3 wishes.py explode  1 to 8 abilities, all combinations
import sys
from itertools import combinations

def empty(self): return None                                # the sign "not really"
def body(word): return lambda self: word
Figure = type("Figure", (), {})
Bird = type("Bird", (Figure,), {"walk": body("walks"), "fly": body("flies")})
Duck = type("Duck", (Bird,), {"swim": body("swims")})
Rubber = type("RubberDuck", (Duck,), {"walk": empty, "fly": empty})
Croc = type("Crocodile", (Figure,), {"walk": body("crawls"), "swim": body("lurks")})
Winged = type("WingedCrocodile", (Croc, Bird), {})
Drone = type("Drone", (Bird,), {"walk": empty, "shoot": body("shoots")})
Pond = type("Figure", (), {})
Walk, Fly, Swim, Shoot = (type(n, (), {"run": body(n)}) for n in ("Walk", "Fly", "Swim", "Shoot"))

WISHES = [("duck", [Figure, Bird, Duck], [Pond, Walk, Fly, Swim]),
          ("rubber duck", [Rubber], []),
          ("winged crocodile", [Croc, Winged], []),
          ("drone that shoots", [Drone], [Shoot])]

def abilities(cls): return [n for n in ("walk", "fly", "swim", "shoot") if n in vars(cls)]

def after_each_wish():
    tree, parts, rows = [], [], []
    for wish, new, new_parts in WISHES:
        tree += new; parts += new_parts
        bodies = [(c, a) for c in tree for a in abilities(c)]
        signs = sum(vars(c)[a] is empty for c, a in bodies)
        rows.append((wish, len(tree), len(bodies) - signs, signs, len(parts)))
    return rows

def explode(n):
    """One class per combination, single parents, nothing inherited that has to be emptied."""
    names = [f"ability{i}" for i in range(n)]
    classes, written = {(): type("Figure", (), {})}, 0
    for size in range(1, n + 1):
        for combo in combinations(names, size):
            parent, new = classes[combo[:-1]], combo[-1]    # the parent lacks one ability
            classes[combo] = type("+".join(combo), (parent,), {new: body(new)})
            written += 1
            assert all(hasattr(classes[combo], a) == (a in combo) for a in names)
    parts = [type(name, (), {"run": body(name)}) for name in names]
    assert len(classes) == 2 ** n and written == 2 ** n - 1
    return n, len(classes), written, len(parts) + 1

if __name__ == "__main__":
    if sys.argv[1:] == ["explode"]:
        print("abilities  classes  methods written  with parts: classes")
        for n in range(1, 9): print("{:9} {:8} {:16} {:20}".format(*explode(n)))
    else:
        print("after the wish        classes  written  emptied | with parts: classes")
        for row in after_each_wish(): print("{:21} {:7} {:8} {:8} | {:19}".format(*row))
        assert [r[1:] for r in after_each_wish()] == [(3, 3, 0, 4), (4, 3, 2, 4), (6, 5, 2, 4), (7, 6, 3, 5)]
