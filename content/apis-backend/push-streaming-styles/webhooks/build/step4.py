"""Step 4: a slip is only borrowed. Workers are killed in the middle of their work, and nothing gets lost."""
import atexit, json, os, signal, subprocess, sys, time
from step1 import open_shop, post
from step2 import connect, new_db, note, order_paid
from step3 import Bo, wait_for

LEASE = 1.0                                                  # seconds. More than one whole call (0.5)

def claim(db):
    """Like step 2, but the slip comes back by itself: "sending" ends when the lease ends."""
    now = time.time()
    db.execute("BEGIN IMMEDIATE")
    row = db.execute("""SELECT d.id, d.attempts + 1, p.url, e.body FROM deliveries d JOIN endpoints p ON p.id = d.endpoint
                        JOIN events e ON e.id = d.event
                        WHERE (d.state = 'waiting' AND d.next_at <= ?) OR (d.state = 'sending' AND d.lease_until <= ?)
                        ORDER BY d.next_at LIMIT 1""", (now, now)).fetchone()
    if row: db.execute("UPDATE deliveries SET state = 'sending', attempts = ?, lease_until = ? WHERE id = ?", (row[1], now + LEASE, row[0]))
    db.execute("COMMIT")
    return row

def worker(path, stop_at):
    """A program of its own. At the point `stop_at` it says so and stands still, so that it can be killed exactly there."""
    def point(name):
        if name == stop_at: print(name, flush=True); sys.stdin.read()
    db = connect(path)
    while db.execute("SELECT 1 FROM deliveries WHERE state IN ('waiting', 'sending')").fetchone():
        job = claim(db)
        if not job: time.sleep(0.01); continue
        slip, attempt, url, body = job
        point("slip taken")
        heard = post(url, json.loads(body))
        point("answer heard")
        note(db, slip, attempt, heard)
        point("answer noted")

children = []
def start(path, stop_at="never"):
    child = subprocess.Popen([sys.executable, os.path.abspath(__file__), "worker", path, stop_at], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    children.append(child)
    return child

def clean_up():
    for child in children:
        if child.poll() is None: child.kill()
        child.wait()

def main():
    atexit.register(clean_up)
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(1))
    print("killed when       calls  parcels  slip       attempts")
    for place in ("slip taken", "answer heard", "answer noted"):
        folder, path = new_db(); db = connect(path)
        bo = Bo(os.path.join(folder.name, "bo.db")); shop = open_shop(bo.on_event)
        db.execute("INSERT INTO endpoints VALUES (1, 'Bo', ?)", (f"http://127.0.0.1:{shop.server_port}/orchard",))
        order_paid(db, "ord_7Q2M9KX4", "evt_5C8W2NTR")
        first = start(path, place)
        assert first.stdout.readline().strip() == place      # the worker stands exactly there
        first.send_signal(signal.SIGKILL); first.wait()      # kill -9: no goodbye, no clean-up
        second = start(path)
        assert second.wait(10) == 0
        wait_for(lambda: bo.count("notebook WHERE state = 'done'") == 1)
        state, attempts = db.execute("SELECT state, attempts FROM deliveries").fetchone()
        print(f"{place:16}  {bo.calls:5}  {bo.count('parcels'):7}  {state:9}  {attempts:8}")
        assert (state, bo.count("parcels")) == ("delivered", 1)

if __name__ == "__main__":
    if sys.argv[1:2] == ["worker"]: worker(sys.argv[2], sys.argv[3])
    else: main()
