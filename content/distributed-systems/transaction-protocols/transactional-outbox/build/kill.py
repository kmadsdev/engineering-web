# Break it: the shop and the relay as real programs. Each is killed at every point where it could stop.
import sqlite3, subprocess, sys, tempfile

SHOP = "CREATE TABLE IF NOT EXISTS orders (id INTEGER PRIMARY KEY); CREATE TABLE IF NOT EXISTS outbox (number INTEGER PRIMARY KEY, what TEXT)"

def point(name):                                # tells the parent where we are, and waits for its word
    print(name, flush=True)
    sys.stdin.readline()

def child(role, folder):
    shop = sqlite3.connect(folder + "/shop.db", isolation_level=None, timeout=5)
    if role == "shop":
        point("start");           shop.execute("BEGIN IMMEDIATE")
        point("begun");           shop.execute("INSERT INTO orders VALUES (7001)")
        point("order written");   shop.execute("INSERT INTO outbox VALUES (7001, 'order.created')")
        point("event written");   shop.execute("COMMIT")
        point("committed")
    else:
        broker = sqlite3.connect(folder + "/broker.db", isolation_level=None, timeout=5)
        point("start");           rows = shop.execute("SELECT number, what FROM outbox ORDER BY number").fetchall()
        for number, what in rows:
            point("read");        broker.execute("INSERT INTO messages VALUES (?, ?)", (number, what))
            point("sent");        shop.execute("DELETE FROM outbox WHERE number = ?", (number,))
            point("deleted")
    print("end", flush=True)

def run(role, folder, kill_at=None):
    p = subprocess.Popen([sys.executable, __file__, role, folder], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    try:
        for line in p.stdout:
            if line.strip() == kill_at:
                p.kill()                        # no goodbye, no clean-up
                break
            if line.strip() == "end":
                break
            p.stdin.write("go\n"); p.stdin.flush()
    finally:
        p.kill() if p.poll() is None and kill_at else None
        p.wait(); p.stdout.close()
        try: p.stdin.close()
        except BrokenPipeError: pass

def play(role, at):
    with tempfile.TemporaryDirectory() as folder:
        shop, broker = sqlite3.connect(folder + "/shop.db"), sqlite3.connect(folder + "/broker.db")
        shop.executescript(SHOP); broker.executescript("CREATE TABLE messages (number INTEGER, what TEXT)")
        run("shop", folder, at if role == "shop" else None)
        run("relay", folder, at if role == "relay" else None)
        run("relay", folder)                    # somebody starts the relay again
        orders = shop.execute("SELECT count(*) FROM orders").fetchone()[0]
        copies = broker.execute("SELECT count(*) FROM messages").fetchone()[0]
        left = shop.execute("SELECT count(*) FROM outbox").fetchone()[0]
        shop.close(); broker.close()
        assert left == 0 and (copies >= 1) == (orders == 1)      # never one without the other
        return orders, copies

if __name__ == "__main__":
    if len(sys.argv) == 3:
        child(*sys.argv[1:])
    else:
        print("killed at                 orders   messages")
        for role, points in (("shop", ("start", "begun", "order written", "event written", "committed")),
                             ("relay", ("start", "read", "sent", "deleted"))):
            for at in points:
                orders, copies = play(role, at)
                print(f"{role + ': ' + at:25} {orders:6} {copies:10}")
