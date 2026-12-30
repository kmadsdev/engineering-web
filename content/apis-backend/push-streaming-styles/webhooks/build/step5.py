"""Step 5: a small switchboard with four lines, and the rule that nobody may hold more than one of them."""
import json, sys, threading, time
from step1 import open_shop, post
from step2 import connect, new_db, note, order_paid
from step3 import wait_for

LINES, LEASE = 4, 1.0
RULE = """AND (SELECT count(*) FROM deliveries s WHERE s.endpoint = d.endpoint AND s.state = 'sending' AND s.lease_until > :now) < 1"""

def claim(db, rule):
    now = time.time()
    db.execute("BEGIN IMMEDIATE")
    row = db.execute(f"""SELECT d.id, d.attempts + 1, p.url, e.body FROM deliveries d JOIN endpoints p ON p.id = d.endpoint
                         JOIN events e ON e.id = d.event
                         WHERE ((d.state = 'waiting' AND d.next_at <= :now) OR (d.state = 'sending' AND d.lease_until <= :now)) {rule}
                         ORDER BY d.next_at, d.id LIMIT 1""", {"now": now}).fetchone()
    if row: db.execute("UPDATE deliveries SET state = 'sending', attempts = ?, lease_until = ? WHERE id = ?", (row[1], now + LEASE, row[0]))
    db.execute("COMMIT")
    return row

def line(path, rule, closing_time):
    """One telephone line: a thread with its own connection to the database."""
    db = connect(path)
    while not closing_time.is_set():
        job = claim(db, rule)
        if not job: time.sleep(0.01); continue
        note(db, job[0], job[1], post(job[2], json.loads(job[3])))

def morning(rule):
    """Twelve boats for Sanna, who talks about her knee, then the Solveig for the ten others. Returns when the tenth knew it."""
    folder, path = new_db(); db = connect(path)
    heard_at = []
    def sanna(event): time.sleep(0.7); return 200            # she always gets there in the end, after the 0.5 s
    def other(event): heard_at.append(time.time()); return 200
    slow, good = open_shop(sanna), open_shop(other)
    db.execute("INSERT INTO endpoints VALUES (1, 'Sanna', ?)", (f"http://127.0.0.1:{slow.server_port}/",))
    for boat in range(12): order_paid(db, f"ord_sanna_{boat}", f"evt_sanna_{boat}")
    db.execute("DELETE FROM endpoints")
    db.executemany("INSERT INTO endpoints VALUES (?, ?, ?)", [(1, 'Sanna', f"http://127.0.0.1:{slow.server_port}/")]
                   + [(n, f"shop {n}", f"http://127.0.0.1:{good.server_port}/") for n in range(2, 12)])
    order_paid(db, "ord_solveig", "evt_solveig")
    start, closing_time = time.time(), threading.Event()
    threads = [threading.Thread(target=line, args=(path, rule, closing_time)) for _ in range(LINES)]
    for t in threads: t.start()
    wait_for(lambda: len(heard_at) == 10)
    closing_time.set()
    for t in threads: t.join()
    return max(heard_at) - start

if __name__ == "__main__":
    print(f"By hand, one line for all: 12 calls x 0.5 s / {LINES} lines = {12 * 0.5 / LINES} s")
    shared, own = morning(""), morning(RULE)
    print(f"One line for all:          the ten others know it after about {round(shared * 2) / 2} s")
    print(f"One call per shop:         the ten others know it after less than 0.5 s")
    assert 1.4 < shared < 3 and own < 0.5
