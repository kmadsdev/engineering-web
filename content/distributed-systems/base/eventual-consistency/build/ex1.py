# Exercise 1: both write on the same day, and the rule looks only at the date.
from step1 import NAMES
from step2 import all_orders
from step3 import later

def date_only(mine, hers):
    return hers if hers[0] > mine[0] else mine                     # same date: everybody keeps her own

def differ(rule):
    n = 0
    for meetings in all_orders():
        old = ("1950-01-01", "Grandma", "3 eggs")
        eggs = {"Alma": old, "Berit": ("2026-04-12", "Berit", "2 eggs"), "Corinna": old, "Dagny": ("2026-04-12", "Dagny", "4 eggs")}
        for a, b in meetings:
            eggs[a], eggs[b] = rule(eggs[a], eggs[b]), rule(eggs[b], eggs[a])
        n += len(set(eggs.values())) > 1
    return n

print(f"date only:        books differ after {differ(date_only):,} of 46,080 orders")
print(f"date, then name:  books differ after {differ(later):,} of 46,080 orders")
