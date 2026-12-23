# Exercise 3: the worker is slow. Ana must see her own photo at once. Run: python3 answer3.py
from heapq import merge
from step1 import OLD, db, write
from step2 import fill_in, followers, trays
jobs = []

def post(author, text, hour=0):
    pid = write(author, text, hour); jobs.append((pid, author)); return pid        # story and job, no tray yet

def worker():
    while jobs:
        pid, author = jobs.pop(0)
        for who in followers(author): trays[who].appendleft((pid, author))

def feed(who, n=3):
    own = db.execute("SELECT id, author FROM post WHERE author = ? ORDER BY id DESC LIMIT 20", (who,)).fetchall()
    return [r[0] for r in fill_in([pid for pid, _ in merge(sorted(trays[who], reverse=True), own, reverse=True)][:n])]

for p in OLD: post(*p)
worker()
mine = post("Ana", "Sunrise over the harbor")
print("before the worker: Ana sees", feed("Ana"), " Rui sees", feed("Rui"))
worker()
print("after the worker:  Ana sees", feed("Ana"), " Rui sees", feed("Rui"))
assert feed("Ana") == [mine]
