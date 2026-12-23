# What a team gets to see: one number, one price per piece, the largest causes. Run: step4.py [team]
import sys
from step3 import *

PIECES = {"search": (64000, "search"), "payments": (5000, "payment"),
          "checkout": (4250, "order"), "mail": (35000, "mail")}
BEFORE = {"search": 312.00, "payments": 305.00, "checkout": 290.00, "mail": 70.00}      # last month

def report(team, rows):
    own, cents = discounted(rows)
    total = bill(own, cents, WEEKS)[team] / 100
    n, piece = PIECES[team]
    print(f"{team.upper()}, this month: ${total:.2f}, last month ${BEFORE[team]:.2f}, {total - BEFORE[team]:+.2f}")
    print(f"  per {piece}: {total * 100 / n:.2f} cents ({n:,} of them)")
    mine = sorted((r for r in rows if owner(r) == team), key=lambda r: -r["cents"])
    for r in mine[:3]: print(f"  {r['what']:24}{r['cents'] / 100:9.2f}  found by {'account' if r['account'] == team else 'tag'}")
    print(f"  {'discount on servers':24}{(own[team] - sum(r['cents'] for r in mine)) / 100:9.2f}")
    print(f"  {'your share of the pot':24}{total - own[team] / 100:9.2f}  {WEEKS[team]} of {sum(WEEKS.values())} weeks")

if __name__ == "__main__":
    for t in sys.argv[1:] or TEAMS: report(t, read())
