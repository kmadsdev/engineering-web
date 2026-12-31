# A core that takes its steps in any order, unless a word forbids it. Run: python3 step3.py
from step2 import BOX, LADDER, one_memory, pocket, possible, put, value

def must_wait(early, late):                      # may `late` not overtake `early`?
    (kind1, place1, x1, order1), (kind2, place2, x2, order2) = early, late
    return ("fence" in (kind1, kind2)
            or place1 == place2                  # the same place: always in order
            or (x1 == x2 and "read" in (kind1, kind2))   # both use the same note
            or order1 == "acquire" or (kind1, order1) == ("read", "seq_cst")       # nothing passes an acquire upwards
            or order2 == "release" or (kind2, order2) == ("write", "seq_cst")      # nothing passes a release downwards
            or order1 == order2 == "seq_cst")

def any_order(state):
    programs, pockets, memory, notes = state
    for me, steps in enumerate(programs):
        for i, late in enumerate(steps):
            if any(must_wait(early, late) for early in steps[:i]): continue
            kind, place, x, _ = late
            rest = programs[:me] + (steps[:i] + steps[i + 1:],) + programs[me + 1:]
            if kind == "fence": yield rest, pockets, memory, notes
            if kind == "write": yield rest, pockets, put(memory, place, value(x, notes)), notes
            if kind == "read": yield rest, pockets, memory, put(notes, x, dict(memory).get(place, 0))

MODELS = (one_memory, pocket, any_order)
if __name__ == "__main__":
    tests = (("no words", BOX), ("release only", BOX.replace("flag = 1", "flag = 1 release")),
             ("acquire only", BOX.replace("r1 = flag", "r1 = flag acquire")),
             ("both", BOX.replace("flag = 1", "flag = 1 release").replace("r1 = flag", "r1 = flag acquire")))
    print("flag up, no jars?", *(f"{m.__name__:>11}" for m in MODELS))
    for name, text in tests:
        print(f"{name:17}", *(f"{'possible' if possible(text, {'r1': 1, 'r2': 0}, m) else '-':>11}" for m in MODELS))
