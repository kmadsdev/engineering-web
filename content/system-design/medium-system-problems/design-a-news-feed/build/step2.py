# Step 2: a tray per person. Whoever posts puts the number into the trays. Run: python3 step2.py
from collections import defaultdict, deque
from step1 import NEW, OLD, db, show, write

trays = defaultdict(lambda: deque(maxlen=800))       # newest note first, note 801 falls out
notes = 0

def followers(author):
    return [w for (w,) in db.execute("SELECT who FROM follow WHERE whom = ?", (author,))]

def post(author, text, hour=0):
    global notes
    pid = write(author, text, hour)                  # the story, once
    for who in followers(author):                    # its number, once per follower
        trays[who].appendleft((pid, author)); notes += 1
    return pid

def fill_in(ids):                                    # fetch the stories last, all in one question
    marks = ",".join("?" * len(ids))
    found = {r[0]: r for r in db.execute(f"SELECT id, author, text FROM post WHERE id IN ({marks})", ids)}
    return [found[i] for i in ids if i in found]     # IN has no order, and a deleted post is simply missing

if __name__ == "__main__":
    for p in OLD + NEW: post(*p)
    print("Rui's tray", [pid for pid, _ in trays["Rui"]])
    show(fill_in([pid for pid, _ in trays["Rui"]][:3]))
    print(len(OLD + NEW), "posts,", notes, "notes")
