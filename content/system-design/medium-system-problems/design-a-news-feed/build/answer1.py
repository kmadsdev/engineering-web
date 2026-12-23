# Exercise 1: Rui unfollows Bia, and Ana deletes her photo. No tray is touched. Run: python3 answer1.py
from step1 import NEW, OLD, db
from step2 import fill_in, trays
from step3 import candidates, post

def feed(who, n=3):
    mine = {w for (w,) in db.execute("SELECT whom FROM follow WHERE who = ?", (who,))} | {who}
    ids, page = [pid for pid, a in candidates(who) if a in mine], []
    while ids and len(page) < n:                     # some are missing after the last look: fetch more
        take = ids[:n - len(page)]; ids = ids[len(take):]
        page += fill_in(take)
    return page

for p in OLD + NEW: post(*p)
print("before  ", [r[0] for r in feed("Rui")])
db.execute("DELETE FROM follow WHERE who = 'Rui' AND whom = 'Bia'")
db.execute("DELETE FROM post WHERE id = 512")
print("after   ", [r[0] for r in feed("Rui")])
print("his tray", [pid for pid, _ in trays["Rui"]])
for i in range(6): post("Ana", f"photo {i}")         # 514 to 519
db.execute("DELETE FROM post WHERE id IN (518, 517, 515)")
print("later   ", [r[0] for r in feed("Rui")])       # asks for 3, then for 2, then for 1
assert [r[0] for r in feed("Rui")] == [519, 516, 514]
