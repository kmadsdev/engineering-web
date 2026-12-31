# Step 4: the same idea with money. One calculator, three price rules, chosen by a name.
import sys
from collections import namedtuple
from step1 import ENTRIES

Visit = namedtuple("Visit", "basket hour")  # everything that a rule may look at
CENTS_PER_KG = 300

def regular(visit):
    return CENTS_PER_KG * sum(p.kg for p in visit.basket)

def evening(visit):                         # 20 % off from 17:00 on
    full = regular(visit)
    return full - full * 20 // 100 if visit.hour >= 17 else full

def third_free(visit):                      # of each three, the lightest costs nothing
    kgs = sorted((p.kg for p in visit.basket), reverse=True)
    return CENTS_PER_KG * (sum(kgs) - sum(kgs[2::3]))

RULES = {"regular": regular, "evening": evening, "third-free": third_free}

def find_rule(name):
    if name not in RULES:
        raise ValueError(f"no rule called {name!r}, there are: {', '.join(RULES)}")
    return RULES[name]

if __name__ == "__main__":
    try:
        rule = find_rule(sys.argv[1] if len(sys.argv) > 1 else "regular")
    except ValueError as problem:
        print("not started:", problem)
        sys.exit()
    a, b, c, d, e = ENTRIES
    by_hand = {  # basket, hour: what each rule has to give, worked out on paper
        ((), 18): (0, 0, 0), ((a,), 18): (4200, 3360, 4200),
        ((a, b, e), 16): (10200, 10200, 7500), ((a, b, e), 18): (10200, 8160, 7500)}
    for (basket, hour), cents in by_hand.items():
        visit = Visit(basket, hour)
        assert tuple(r(visit) for r in RULES.values()) == cents, (basket, hour)
        names = " ".join(p.name for p in basket) or "nothing"
        print(f"{names:8} at {hour}:00  {rule(visit) / 100:7.2f} euros")
