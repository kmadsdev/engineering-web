# Exercise 2: how often have we cooked the dumplings? All four count, and nothing may get lost.
from step1 import NAMES
from step2 import all_orders

cooked = {"Alma": 5, "Berit": 2, "Corinna": 0, "Dagny": 4}         # 11 in all
one_number, own_lines = set(), set()
for meetings in all_orders():
    number = dict(cooked)
    lines = {n: {n: cooked[n]} for n in NAMES}                     # one line per sister, only she raises it
    for a, b in meetings:
        number[a] = number[b] = max(number[a], number[b])
        merged = {n: max(lines[a].get(n, 0), lines[b].get(n, 0)) for n in NAMES}
        lines[a], lines[b] = dict(merged), dict(merged)
    one_number |= set(number.values())
    own_lines |= {sum(l.values()) for l in lines.values()}
print("one number, the larger wins:", *one_number)
print("a line per sister, then add:", *own_lines)
assert own_lines == {sum(cooked.values())}
