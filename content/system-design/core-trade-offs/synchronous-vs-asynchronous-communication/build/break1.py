"""When is a 202 honest? Run: python3 accept.py   A server says "202" for each order and is killed in the middle
(SIGKILL: the system ends it at once, it can't save anything any more).
memory: 202 after appending to a list, saved to disk in groups of 100.   commit: 202 after the COMMIT of its own row."""
import os, signal, sqlite3, subprocess, sys, tempfile

def server(mode, path):
    db = sqlite3.connect(path, isolation_level=None)
    db.execute("CREATE TABLE inbox(order_id INTEGER PRIMARY KEY)")
    waiting = []
    for order in range(1, 10_001):
        if mode == "commit":
            db.execute("INSERT INTO inbox VALUES (?)", (order,))      # autocommit: durable against a dead process
        else:
            waiting.append((order,))
            if len(waiting) == 100:
                db.execute("BEGIN"); db.executemany("INSERT INTO inbox VALUES (?)", waiting); db.execute("COMMIT")
                waiting.clear()
        sys.stdout.write(f"202 {order}\n"); sys.stdout.flush()                                 # the promise to the customer

def crash(mode, after):
    with tempfile.TemporaryDirectory() as d:
        path = os.path.join(d, "inbox.db")
        p = subprocess.Popen([sys.executable, __file__, mode, path], stdout=subprocess.PIPE, text=True)
        promised = set()
        for line in p.stdout:
            if not line.endswith("\n"): break                           # killed in the middle of a word: nobody could read it
            promised.add(int(line.split()[1]))
            if len(promised) == after: p.send_signal(signal.SIGKILL)  # what is still in the pipe was promised too
        p.wait()
        kept = {r[0] for r in sqlite3.connect(path).execute("SELECT order_id FROM inbox")}
    print(f"{mode:7} promised {len(promised):5}  kept {len(kept):5}  promised and lost {len(promised - kept):3}"
          f"  kept without promise {len(kept - promised):2}")

if len(sys.argv) == 3: server(sys.argv[1], sys.argv[2])
else:
    for mode in ("memory", "commit"):
        for after in (250, 777, 1234): crash(mode, after)
