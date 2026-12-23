# Step 3: walls for famous people, and a last look before anything is shown. Run: python3 step3.py
from heapq import merge
from step1 import NEW, OLD, db, follow, show, write
from step2 import fill_in, followers, trays

LINE = 1_000                                         # more followers than this: a wall
walls, blocked, work = {}, {"Rui": {"Caio"}}, {"notes": 0}

def famous(author):
    return db.execute("SELECT count(*) FROM follow WHERE whom = ?", (author,)).fetchone()[0] > LINE

def post(author, text, hour=0):
    pid = write(author, text, hour)
    if famous(author):
        walls.setdefault(author, []).insert(0, (pid, author)); work["notes"] += 1
    else:
        for who in followers(author):
            trays[who].appendleft((pid, author)); work["notes"] += 1
    return pid

def candidates(who):
    mine = {w for (w,) in db.execute("SELECT whom FROM follow WHERE who = ?", (who,))}
    tray = sorted(trays[who], reverse=True)          # with many workers, an old note can land on top of a new one
    notes = merge(tray, *(walls[a] for a in walls if a in mine), reverse=True)
    notes = dict.fromkeys(notes)                     # an author who crosses the line lies in both, for a while
    return [(pid, a) for pid, a in notes if a not in blocked.get(who, ())]

def feed(who, n=3):
    return fill_in([pid for pid, _ in candidates(who)[:n]])

if __name__ == "__main__":
    for i in range(5_000): follow(f"fan{i}", "Lua")
    for p in OLD + NEW: post(*p)
    print("Rui's tray", [pid for pid, _ in trays["Rui"]], " Lua's wall", [pid for pid, _ in walls["Lua"]])
    show(feed("Rui"))
    print("notes written:", work["notes"], " without the wall:", work["notes"] - 1 + 5_002)
