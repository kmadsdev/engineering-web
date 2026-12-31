# The tea shop of the page: 50 files, sorted into 8 folders in two ways. What does each way cost?
# Run: python3 shop.py wishes | arrows | reach | days
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step4 import share, reach

TOPICS = ["catalog", "cart", "checkout", "payment", "giftcards", "shipping", "accounts"]
LAYERS = ["pages", "api", "checks", "services", "models", "queries"]
MAILS = ["checkout", "giftcards", "shipping", "accounts"]
TOOLS = ["money", "dates", "log", "config"]
FILES = [(t, l) for t in TOPICS for l in LAYERS] + [(t, "mails") for t in MAILS] + [(x, "utils") for x in TOOLS]
by_layer = lambda f: f[1]                                    # services/payment.py
by_topic = lambda f: "shared" if f[1] == "utils" else f[0]   # payment/services.py
CUTS = {"by layer": (by_layer, LAYERS + ["mails", "utils"]), "by feature": (by_topic, TOPICS + ["shared"])}

ARROWS = set()                                               # (user, used)
for t in TOPICS:
    ARROWS |= {((t, a), (t, b)) for a, b in (("pages", "api"), ("api", "checks"), ("api", "services"), ("checks", "models"),
                                             ("services", "models"), ("services", "queries"), ("queries", "models"))}
    ARROWS |= {((t, a), (b, "utils")) for a, b in (("services", "log"), ("models", "money"), ("pages", "dates"), ("queries", "config"))}
for t in MAILS:
    ARROWS |= {((t, "services"), (t, "mails")), ((t, "mails"), (t, "models")), ((t, "mails"), ("dates", "utils"))}
ARROWS |= {((a, "services"), (b, "services")) for a, b in (("cart", "catalog"), ("checkout", "cart"), ("checkout", "payment"),
                                                          ("checkout", "shipping"), ("payment", "giftcards"), ("giftcards", "accounts"))}

WISHES = {"gift cards pay for part of an order": [("payment", l) for l in LAYERS] + [("giftcards", "services"), ("giftcards", "queries"),
                                                  ("checkout", "services"), ("checkout", "mails")],
          "a phone number for the driver": [("shipping", l) for l in LAYERS + ["mails"]],
          "price per 100 g in the catalog": [("catalog", l) for l in ("pages", "api", "services", "models", "queries")],
          "a new look for all pages": [(t, "pages") for t in TOPICS],
          "another database": [(t, "queries") for t in TOPICS] + [("config", "utils")]}
opened = lambda files, cut: sorted({cut(f) for f in files})

def needs(arrows, name=lambda f: f):
    out = {name(f): set() for f in FILES}
    for a, b in arrows:
        if name(a) != name(b):
            out[name(a)].add(name(b))
    return out

def wishes():
    print(f"{'wish':37}  files  by layer  by feature")
    rows = [(w, len(files), len(opened(files, by_layer)), len(opened(files, by_topic))) for w, files in WISHES.items()]
    for w, n, a, b in rows:
        print(f"{w:37}  {n:5}  {a:8}  {b:10}")
    assert [r[1:] for r in rows] == [(10, 7, 3), (7, 7, 1), (5, 5, 1), (7, 1, 7), (8, 2, 8)]      # counted by hand
    feature, technical = [[sum(r[k] for r in part) / len(part) for k in (2, 3)] for part in (rows[:3], rows[3:])]
    print(f"mean of the three feature wishes: {feature[0]:.2f} and {feature[1]:.2f}")
    print(f"mean of the two technical wishes: {technical[0]:.2f} and {technical[1]:.2f}")
    gain, loss = feature[0] - feature[1], technical[1] - technical[0]
    print(f"both cuts cost the same if {100 * gain / (gain + loss):.0f} % of the wishes are technical")

def arrows():
    for title, (cut, order) in CUTS.items():
        inside = sum(cut(a) == cut(b) for a, b in ARROWS)
        table = needs(ARROWS, cut)
        print(f"{title}: {len(ARROWS)} arrows between files, {inside} stay inside a module ({100 * inside / len(ARROWS):.0f} %), "
              f"{sum(map(len, table.values()))} of 56 arrows between modules exist")
        for a in order:
            print(f"  {a:9} " + " ".join("#" if a == b else "x" if b in table[a] else "." for b in order))

def reach_table():
    extra = [("as planned", None), ("log asks accounts for a name", (("log", "utils"), ("accounts", "services"))),
             ("accounts looks into the cart", (("accounts", "services"), ("cart", "services"))),
             ("cart opens the checkout", (("cart", "services"), ("checkout", "services")))]
    have = set(ARROWS)
    assert len(reach(needs(have))["catalog", "pages"]) == 10     # by hand: its 6 layers, log, money, dates, config
    print("added arrow                    arrows   share  the checkout's mail is felt by")
    for name, arrow in extra:
        have |= {arrow} if arrow else set()
        table = needs(have)
        print(f"{name:29}  {len(have):6}  {100 * share(table):4.1f} %  {sum(('checkout', 'mails') in r for r in reach(table).values())} of 50 files")

def days():                                                  # set: a file takes half a day, handing over to another team two days
    teams = {"by layer": [("data", ["models", "queries"]), ("rules", ["checks", "services"]), ("web", ["pages", "api"]), ("post", ["mails", "utils"])],
             "by feature": [("money", ["payment", "giftcards"]), ("sale", ["catalog", "cart", "checkout"]), ("rest", ["shipping", "accounts", "shared"])]}
    files = WISHES["gift cards pay for part of an order"]
    for title, (cut, _) in CUTS.items():
        day, first = 0.0, True
        print(title)
        for team, folders in teams[title]:
            mine = [f for f in files if cut(f) in folders]
            if mine:
                day += 0 if first else 2
                first = False
                print(f"  day {day:4.1f} to {day + len(mine) / 2:4.1f}  {team:5} opens {len(mine)} file{'s' if len(mine) > 1 else ''} in {', '.join(opened(mine, cut))}")
                day += len(mine) / 2
        print(f"  done after {day:g} days")

if __name__ == "__main__":
    parts = {"wishes": wishes, "arrows": arrows, "reach": reach_table, "days": days}
    word = sys.argv[1] if len(sys.argv) == 2 else ""
    if word not in parts:
        sys.exit("Say one of: " + ", ".join(parts))
    parts[word]()
