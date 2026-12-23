# Whose line is it? First the account, then the tag. What has no owner goes into the pot.
import csv, io

BILL = """account,tag,what,units,dollars
search,,servers,4,200.00
payments,,servers,4,200.00
checkout,,servers,4,200.00
mail,,servers,1,50.00
common,,discount for servers,,-130.00
common,checkout,load-test servers,24,240.00
common,search,storage,,80.00
common,payments,storage,,60.00
common,checkout,storage,,30.00
common,mail,storage,,10.00
common,,storage,,60.00
common,,network and support,,200.00
"""
TEAMS = ["search", "payments", "checkout", "mail"]
INVOICE = 120000                                    # what the provider wants, in cents

def read(text=BILL):
    rows = list(csv.DictReader(io.StringIO(text)))
    for r in rows: r["cents"] = round(float(r["dollars"]) * 100)
    return rows

def owner(row):
    if row["account"] in TEAMS: return row["account"]   # the room
    if row["tag"] in TEAMS: return row["tag"]           # the name on the food
    return None                                         # nobody

def collect(rows):
    own, pot = dict.fromkeys(TEAMS, 0), []
    for r in rows:
        if owner(r): own[owner(r)] += r["cents"]
        else: pot.append(r)
    return own, pot

def check(cents):
    if cents != INVOICE: raise SystemExit(f"STOP: {cents - INVOICE:+d} cent against the invoice")

if __name__ == "__main__":
    own, pot = collect(read())
    for t in TEAMS: print(f"{t:9}{own[t] / 100:9.2f}")
    for r in pot: print(f"  pot: {r['what']:21}{r['cents'] / 100:9.2f}")
    check(sum(own.values()) + sum(r["cents"] for r in pot))
    print("owners and pot together: 1200.00, as on the invoice")
