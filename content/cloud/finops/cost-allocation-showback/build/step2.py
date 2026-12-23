# The pot is split by a key, and no cent gets lost.
from step1 import *

HEADS = {"search": 1, "payments": 1, "checkout": 1, "mail": 1}
WEEKS = {"search": 4, "payments": 4, "checkout": 4, "mail": 1}

def split(cents, key):
    total = sum(key.values())
    part = {t: cents * k // total for t, k in key.items()}         # rounded down
    rest = cents - sum(part.values())                              # so a few cents are left
    for t in sorted(key, key=lambda t: -(cents * key[t] % total))[:rest]:
        part[t] += 1                                               # largest remainder first
    return part

def show(title, *columns):
    print(title)
    for t in TEAMS: print(f"{t:9}" + "".join(f"{c[t] / 100:10.2f}" for c in columns))
    print("sum      " + "".join(f"{sum(c.values()) / 100:10.2f}" for c in columns))

def bill(own, cents, key):
    part = split(cents, key)
    total = {t: own[t] + part[t] for t in TEAMS}
    check(sum(total.values()))
    return total

if __name__ == "__main__":
    own, pot = collect(read())
    cents = sum(r["cents"] for r in pot)
    show("               own  by heads  by weeks", own, bill(own, cents, HEADS), bill(own, cents, WEEKS))
