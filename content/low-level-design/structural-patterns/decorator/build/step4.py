"""Step 4: all 120 orders of the five layers, against the same five visits and five promises."""
import sys
from functools import partial
from itertools import permutations

from step2 import limit
from step3 import LAYERS, ORDER, VISITS, run

PATIENCE = 2500


def promises(order, layers=LAYERS):
    rows, notes = run(order, layers)
    works = [result.startswith("page of") for _, _, result, *_ in rows]
    return {
        "private": rows[2][2] == "page of /leo/today" and not works[3],
        "recovers": works[0],                                   # error, silence, fine: the page comes
        "patient": max(row[3] for row in rows) <= PATIENCE,     # nobody waits longer than this
        "truthful": notes == [(ok, row[3]) for ok, row in zip(works, rows)],
        "modest": max(row[4] for row in rows) <= 1,             # one question to the login a visit
    }


def survey(names, layers=LAYERS):
    return {order: promises(order, layers) for order in permutations(names)}


def report(found):
    print(f"{len(found)} orders")
    for name in ("private", "recovers", "patient", "truthful", "modest"):
        print(f"  {name:8} kept by {sum(kept[name] for kept in found.values()):3}")
    for number in range(6):
        print(f"  {number} promises kept by {sum(sum(kept.values()) == number for kept in found.values()):3}")


if __name__ == "__main__":
    words = sys.argv[1:]
    if words not in ([], ["four"], ["600"]):
        sys.exit("Run: step4.py [four | 600]")
    found = survey(ORDER, dict(LAYERS, limit=partial(limit, ms=600)) if words == ["600"] else LAYERS)
    if words == ["600"]:
        report(found)
        print(*(" > ".join(order) for order, kept in found.items() if all(kept.values())), sep="\n")
    elif words == ["four"]:
        for order, kept in found.items():
            if sum(kept.values()) == 4:
                print(" > ".join(order).ljust(40), "breaks", *(name for name in kept if not kept[name]))
    else:
        report(found)
