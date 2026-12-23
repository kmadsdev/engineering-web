# A credit of 40.00 for the load test arrives after the month was reported.
import step1
from step3 import *
old = bill(*discounted(read()), WEEKS)
step1.INVOICE -= 4000                                             # the provider's new total
new = bill(*discounted(read(BILL + "common,checkout,credit,,-40.00\n")), WEEKS)
for t in TEAMS:
    if new[t] != old[t]: print(f"{t}: {old[t] / 100:.2f} was reported, {new[t] / 100:.2f} is right, book {(new[t] - old[t]) / 100:+.2f} next month")
