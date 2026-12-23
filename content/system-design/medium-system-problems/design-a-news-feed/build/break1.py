# Break it: all trays are gone. Rebuild one, then a thousand. Run: python3 break1.py
import random
from step1 import NEW, OLD, db, follow, show
from step2 import trays
from step3 import famous, feed, post
rows = 0

def rebuild(who, keep=800, meanwhile=None, union=True):
    global rows
    lists = [db.execute("SELECT id, author FROM post WHERE author = ? ORDER BY id DESC LIMIT 20", (a,)).fetchall()
             for (a,) in db.execute("SELECT whom FROM follow WHERE who = ?", (who,)).fetchall() if not famous(a)]
    rows += sum(len(found) + 1 for found in lists)           # each followed person costs one search in the index
    if meanwhile: meanwhile()                                # somebody posts while we're collecting
    found = {note for one in lists for note in one}
    if union: found |= set(trays[who])                       # keep what arrived in the meantime
    trays[who].clear(); trays[who].extend(sorted(found, reverse=True)[:keep])

if __name__ == "__main__":
    r = random.Random(7); town = [f"p{i}" for i in range(2_000)]
    for i in range(5_000): follow(f"fan{i}", "Lua")
    for who in town: follow(who, *r.sample(town, 50))
    for i in range(20_000): post(r.choice(town), f"news {i}")
    for p in OLD + NEW: post(*p)
    trays.clear()
    print("all trays gone, Rui sees"); show(feed("Rui"))
    rebuild("Rui"); print("rebuilt, Rui sees"); show(feed("Rui"))
    rows = 0; rebuild("p1"); one = rows
    rows = 0
    for who in town[:1_000]: rebuild(who)
    print(f"rows read for one tray: {one:,}, for a thousand: {rows:,}. To read one finished tray: 1")
    for union in (False, True):
        new = []; trays["Rui"].clear()
        rebuild("Rui", meanwhile=lambda: new.append(post("Ana", "Just now")), union=union)
        print(f"posted during the rebuild, {'merged' if union else 'replaced'}: in Rui's tray?", (new[0], "Ana") in trays["Rui"])
