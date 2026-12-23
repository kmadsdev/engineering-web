# One wrong letter in a tag, and a careless rounding. Run: break_it.py typo | round | guard
import sys
from step3 import *

typo = read(BILL.replace("common,checkout,load-test", "common,chekout,load-test"))
own, cents = discounted(typo)
if sys.argv[1] == "typo":
    good = bill(*discounted(read()), WEEKS)
    show("              good      typo", good, bill(own, cents, WEEKS))
if sys.argv[1] == "round":
    part = {t: round(cents * k / 13) for t, k in WEEKS.items()}
    print({t: p / 100 for t, p in part.items()})
    try: check(sum(own.values()) + sum(part.values()))
    except SystemExit as stop: print(stop)
if sys.argv[1] == "guard":
    for r in typo:
        if r["tag"] and r["tag"] not in TEAMS: print(f"unknown team \"{r['tag']}\" on {r['what']}: {r['cents'] / 100:.2f}")
    if cents > 0.25 * INVOICE: print(f"STOP: {cents / INVOICE:.0%} of the bill has no owner, the limit is 25 %")
