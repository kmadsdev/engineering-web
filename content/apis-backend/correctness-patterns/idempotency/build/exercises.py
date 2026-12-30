# The answers to the exercises, as runs. Run: python3 exercises.py
import sqlite3, threading, time
from play import Server, call, show, BODY

print("Exercise 1. The same key with another amount")
for version in (4, 5):
    s = Server(version); call()
    show(f"version {version}, now 12.99 EUR", call(body={**BODY, "amount": 1299})); s.stop("")

print("Exercise 2. The record is deleted, then the shop calls again")
s = Server(4); show("first call", call())
sqlite3.connect(f"{s.folder}/shop.db", isolation_level=None).execute("DELETE FROM record")
show("same call after the deletion", call()); s.stop("")

print("Exercise 3. The bank needs 1.5 s, the lease ends after 0.6 s")
s = Server(4, BANK_TIME="1.5")
slow = threading.Thread(target=lambda: show("worker 1, attempt 1", call())); slow.start()
time.sleep(0.8); show("worker 2, attempt 2", call()); slow.join(); s.stop("")

print("Exercise 4. A job that finishes what the shop left behind")
s = Server(4); show("call, server killed after bank", call(crash="after bank"))
s.process.wait(); s.start(); time.sleep(0.7)
book = sqlite3.connect(f"{s.folder}/shop.db")
for (key,) in book.execute("SELECT key FROM record WHERE state = 'started' AND lease_end < ?", (time.time(),)).fetchall():
    show(f"the job calls with {key}", call(key=key))    # works because every order in this toy has the same body
s.stop("")
