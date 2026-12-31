# Exercise 1: a fourth rule. The calculator, find_rule and the other rules stay as they are.
from step1 import ENTRIES
from step4 import RULES, Visit, find_rule, regular

def heavy(visit):                           # 10 % off from 30 kg on
    full = regular(visit)
    return full - full * 10 // 100 if sum(p.kg for p in visit.basket) >= 30 else full

RULES["heavy"] = heavy
a, b, c, d, e = ENTRIES
for basket, cents in (((a, b, e), 9180), ((a, b), 6900)):
    assert find_rule("heavy")(Visit(basket, 16)) == cents
    print(" ".join(p.name for p in basket), cents / 100)
