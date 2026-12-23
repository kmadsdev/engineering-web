# Step 5: dice instead of a lock (XFetch)
import math, random, threading, time
from step2 import Database

LIFE = 1.0
db, value, took, end = Database(cores=8), "top ten", 0.08, time.monotonic() + LIFE
found_nothing, rounds = 0, []

def renew():
    global value, took, end
    start = time.monotonic()
    try:
        value = db.query(start + 0.5)
        took, end = time.monotonic() - start, time.monotonic() + LIFE
    except TimeoutError:
        pass                                               # the next reader rolls too

def read():
    global found_nothing
    left = end - time.monotonic()
    if left <= 0: found_nothing += 1
    if -took * math.log(1 - random.random()) >= left:      # the die: rarely long before the end, often just before it
        if not rounds or left > rounds[-1][-1]: rounds.append([])
        rounds[-1].append(left)
        threading.Thread(target=renew).start()
    return value

if __name__ == "__main__":
    random.seed(1)
    while len(rounds) < 4:                                 # about 900 reads a second, until round 4 begins
        read()
        time.sleep(0.001)
    for n, r in enumerate(rounds[:3], 1):
        print(f"round {n}: {len(r)} queries, the first {r[0]:.2f} s before the end")
    print("readers who found an expired value:", found_nothing)
