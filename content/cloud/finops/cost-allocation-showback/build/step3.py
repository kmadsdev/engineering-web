# The discount belongs to the servers that earned it, not into the pot.
from step2 import *

def discounted(rows):
    own, pot = collect(rows)
    discount = sum(r["cents"] for r in pot if "discount" in r["what"])
    weeks = {t: 0 for t in TEAMS}
    for r in rows:
        if r["what"] == "servers": weeks[owner(r)] += int(r["units"])
    part = split(discount, weeks)
    return {t: own[t] + part[t] for t in TEAMS}, sum(r["cents"] for r in pot) - discount

if __name__ == "__main__":
    own, cents = discounted(read())
    show("               own  by heads  by weeks   by cost", own,
         bill(own, cents, HEADS), bill(own, cents, WEEKS), bill(own, cents, own))
    print(f"pot: {cents / 100:.2f}")
