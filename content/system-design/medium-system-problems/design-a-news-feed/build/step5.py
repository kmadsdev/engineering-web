# Step 5: the best first, and nothing twice. Run: python3 step5.py
from step1 import NEW, OLD, db
from step2 import fill_in
from step3 import candidates, post

likes = {("Rui", "Ana"): 0.50, ("Rui", "Bia"): 0.60, ("Rui", "Lua"): 0.20}     # how often he liked theirs
seen = {}

def score(who, author, hour, now=0):
    return likes.get((who, author), 0.05) * 0.5 ** ((now - hour) / 12)           # half as much after 12 hours

def ranked(who, n=2, model_works=True):
    old = seen.setdefault(who, set())
    fresh = [(pid, a) for pid, a in candidates(who) if pid not in old]
    if model_works:
        hours = dict(db.execute("SELECT id, hour FROM post"))
        fresh.sort(key=lambda note: score(who, note[1], hours[note[0]]), reverse=True)
    ids = [pid for pid, _ in fresh[:n]]              # without the model: the newest first, as they lie there
    old.update(ids)
    return fill_in(ids)

if __name__ == "__main__":
    for p in OLD + NEW: post(*p)
    print("1st opening", [f"{r[0]} {r[1]}" for r in ranked("Rui")])
    print("2nd opening", [f"{r[0]} {r[1]}" for r in ranked("Rui")])
    print("3rd opening", [f"{r[0]} {r[1]}" for r in ranked("Rui")], "- he has seen it all")
    seen.clear()
    print("model down ", [f"{r[0]} {r[1]}" for r in ranked("Rui", model_works=False)])
