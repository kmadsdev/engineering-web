# Splits Marola's bill of $1,000,000 over 14 teams: account first, then tag, then a rule. Run: python3 allocate.py
# All money is in whole cents. Shares are set values. The program stops if one cent is missing.
BILL = {"compute": 420480, "databases": 200000, "storage": 101000, "transfer": 123360,    # dollars, worlds.md
        "logs": 27400, "support": 61000, "other": 66760}
SHARE = {"compute": (55, 35), "databases": (70, 25), "storage": (50, 30), "transfer": (30, 10),  # percent of a
         "logs": (40, 20), "support": (0, 0), "other": (45, 30)}          # line: in own accounts, tagged. Rest: shared
WEIGHT = {"checkout": 18, "orders": 14, "search": 12, "seating": 10, "payments": 8, "web": 7, "mobile": 6, "data": 6,
          "partners": 5, "fraud": 4, "tickets": 4, "boxoffice": 3, "mail": 2, "office": 1}        # sums to 100
FIXED = {**{t: 5 for t in WEIGHT}, "checkout": 20, "orders": 20}          # an agreed key, sums to 100

def split(cents, key):                                     # largest remainder: no cent appears or disappears
    total = sum(key.values())
    part = {t: cents * w // total for t, w in key.items()}
    for t in sorted(key, key=lambda t: -(cents * key[t] % total))[:cents - sum(part.values())]: part[t] += 1
    return part

def allocate(rule, saved=0, lose=0):                       # saved: checkout's own cost falls by that many dollars
    bill = {k: v * 100 for k, v in BILL.items()}
    own, how = dict.fromkeys(WEIGHT, 0), dict(account=0, tag=0, shared=0)
    for line, cents in bill.items():
        acc, tag = (cents * p // 100 for p in SHARE[line])
        for name, part in (("account", acc), ("tag", tag)):
            how[name] += part
            for t, c in split(part, WEIGHT).items(): own[t] += c
        how["shared"] += cents - acc - tag
    own["checkout"] -= saved * 100; how["account"] -= saved * 100
    key = {"even": dict.fromkeys(WEIGHT, 1), "proportional": own, "fixed": FIXED}[rule]
    total = {t: own[t] + c for t, c in split(how["shared"], key).items()}
    total["office"] -= lose                                # for the test: a cent goes missing
    want = sum(bill.values()) - saved * 100
    if sum(total.values()) != want: raise SystemExit(f"STOP: {sum(total.values()) - want} cents off")
    return own, how, total

usd = lambda c: f"{c / 100:>14,.2f}"
own, how, _ = allocate("even")
print("found by", *(f"{k} {usd(v).strip()} ({v / 1e6:.1f} %)" for k, v in how.items()), sep="  ")
res = {r: allocate(r)[2] for r in ("even", "proportional", "fixed")}
print(f"{'team':10}{'own cost':>14}{'even':>14}{'proportional':>14}{'fixed':>14}")
for t in WEIGHT: print(f"{t:10}{usd(own[t])}{usd(res['even'][t])}{usd(res['proportional'][t])}{usd(res['fixed'][t])}")
print(f"{'sum':10}{usd(sum(own.values()))}" + usd(sum(res['even'].values())) + usd(sum(res['proportional'].values())) + usd(sum(res['fixed'].values())))
print("checkout stops its load test, 400 machines x 240 h x 0.192 = 18,432.00. Its bill falls by:")
for r in res:
    new = allocate(r, saved=18432)[2]
    print(f"  {r:13}{usd(res[r]['checkout'] - new['checkout'])}   the other 13 teams pay {usd(sum(new.values()) - new['checkout'] - sum(res[r].values()) + res[r]['checkout']).strip()} more")
try: allocate("even", lose=1)
except SystemExit as e: print("test with one lost cent:", e)
