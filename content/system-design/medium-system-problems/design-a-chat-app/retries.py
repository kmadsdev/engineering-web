# 10,000 messages over a bad line: 10 % of the frames and 10 % of the ticks get lost. Run: python3 retries.py
import random, sqlite3
def deliver(dedupe, order, loss=0.10, n=10_000, seed=7):
    r = random.Random(seed); db = sqlite3.connect(":memory:")
    db.execute("create table seen(device text, client_id int, seq int, primary key(device, client_id))")
    seq, sent, arrivals = 0, 0, []
    for cid in range(n):
        while True:                                # Ana sends again until she sees a tick
            sent += 1
            if r.random() < loss: continue         # the frame got lost
            row = db.execute("select seq from seen where device='ana.0' and client_id=?", (cid,)).fetchone()
            if row is None or not dedupe:
                seq += 1
                if row is None: db.execute("insert into seen values('ana.0',?,?)", (cid, seq))
                arrivals.append((seq + r.expovariate(1 / 3), seq, cid))   # network delay, in message gaps
            if r.random() >= loss: break           # the tick came through
    screen = [(s, c) for _, s, c in sorted(arrivals)]
    if order: screen.sort()                        # Rui's phone sorts by number
    lost = n - len({c for _, c in screen}); double = len(screen) - n
    wrong = sum(a[1] > b[1] for a, b in zip(screen, screen[1:]))
    print(f"{'yes' if dedupe else 'no':>10}{'number' if order else 'arrival':>13}{sent:>13,}{lost:>6}{double:>8,}{wrong:>15,}")
print(f"{'seen table':>10}{'sorted by':>13}{'frames sent':>13}{'lost':>6}{'twice':>8}{'out of order':>15}")
deliver(False, False); deliver(True, False); deliver(True, True)
