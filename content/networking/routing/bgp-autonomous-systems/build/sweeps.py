# The forty villages of step 5, with the liar in every place, and with a growing number of villages that check.
# Run: python3 sweeps.py places, or python3 sweeps.py few
import sys
from step5 import PAY, VILLAGES, lost

CUSTOMERS = {v: sum(p == v for _, p in PAY) for v in VILLAGES}
BY_SIZE = sorted((v for v in VILLAGES if v != "Arden"), key=lambda v: (-CUSTOMERS[v], v))

if sys.argv[1:] == ["places"]:                          # the same name from every place
    for liar in BY_SIZE:
        print(f"{liar} {CUSTOMERS[liar]} customers {len(lost(liar))} lost")
elif sys.argv[1:] == ["few"]:                           # the more exact name, mean over all 39 liars
    print("who checks   the largest first   the smallest first")
    for k in range(0, 40, 3):
        means = [sum(len(lost(liar, order[:k], True)) for liar in BY_SIZE) / 39 for order in (BY_SIZE, BY_SIZE[::-1])]
        print(f"{k:10} {means[0]:19.1f} {means[1]:20.1f}")
elif sys.argv[1:]:
    sys.exit("Say: places, or: few")
else:
    print("Say what you want to see: places, or: few")
