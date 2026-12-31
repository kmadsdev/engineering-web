# The slow motion of two transfers, with every waiting thread. Run: python3 slow.py
JOBS = {"Yusra": (0.0, 17, 42), "Stellan": (0.2, 42, 17), "Wren": (3.0, 42)}             # start in ms, then the locks in their order
CHECK, ALARM = 1.0, 1000.0                   # ms between the two locks (the limit of the customer), deadlock_timeout of PostgreSQL

owner, waits, events = {}, {}, []
todo = sorted((start, who, 0) for who, (start, *_ ) in JOBS.items())
def circle(who):
    seen = []
    while who in waits and who not in seen: seen.append(who); who = owner[waits[who]]
    return seen if seen and who == seen[0] else []
while todo:
    now, who, step = todo.pop(0)
    lock = JOBS[who][1 + step]
    if lock in owner:
        waits[who] = lock
        text = f"wants {lock}, waits for {owner[lock]}" + (", the circle is closed" if circle(who) else "")
        if who == "Yusra": todo.append((now + ALARM, "watch", None))
    else:
        owner[lock] = who
        text = f"takes {lock}"
        if step == 0: todo.append((now + CHECK, who, 1))
    events.append((now, who, text))
    todo.sort(key=lambda e: e[0])
    if todo and todo[0][1] == "watch": break
now = todo[0][0]
ring = circle("Yusra")
assert ring == ["Yusra", "Stellan"] and "Wren" in waits
events.append((now, "Yusra", f"looks: {' -> '.join(ring + ring[:1])}, a circle. She's sent back, 17 is free"))
events.append((now, "Stellan", "takes 17, moves 50, gives both back"))
events.append((now, "Wren", "takes 42, pays 10 in and is done"))
for t, who, text in events:
    if t == now and who == "Yusra": print("Locks in memory: this is the end. Rows in PostgreSQL: Yusra's alarm goes off, 1 s after she began to wait")
    print(f"{t:8.1f} ms  {who:8}  {text}")
