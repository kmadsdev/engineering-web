"""Exercise 3: the board at the quay. Bo was closed for too long, and compares his notebook with Orchard's list of events."""
import json, os, urllib.request
from urllib.parse import parse_qs, urlsplit
from step1 import Handler, open_shop
from step2 import connect, new_db, order_paid, work
from step3 import Bo, wait_for

folder, path = new_db(); db = connect(path)
class Board(Handler):
    def do_GET(self):
        after = parse_qs(urlsplit(self.path).query).get("after", ["0"])[0]
        if not (after.isascii() and after.isdigit() and len(after) < 16): return self.answer(400)
        rows = connect(path).execute("SELECT rowid, body FROM events WHERE rowid > ? ORDER BY rowid LIMIT 2", (int(after),)).fetchall()
        body = json.dumps({"events": [json.loads(b) for _, b in rows], "next": rows[-1][0] if rows else None}).encode()
        self.send_response(200); self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body)

bo = Bo(os.path.join(folder.name, "bo.db"))
shop = open_shop(bo.on_event); port = shop.server_port
db.execute("INSERT INTO endpoints VALUES (1, 'Bo', ?)", (f"http://127.0.0.1:{port}/",))
order_paid(db, "ord_1", "evt_1"); work(db, lambda line: None)
shop.shutdown(); shop.server_close()
for n in (2, 3, 4): order_paid(db, f"ord_{n}", f"evt_{n}")
work(db, lambda line: None)                                  # five attempts each, and nobody is there
print("Slips given up:", db.execute("SELECT count(*) FROM deliveries WHERE state = 'failed'").fetchone()[0], " in Bo's notebook:", bo.count("notebook"))
board = open_shop(None); board.RequestHandlerClass = Board
after = 0
while after is not None:
    with urllib.request.urlopen(f"http://127.0.0.1:{board.server_port}/v1/events?after={after}", timeout=2) as page: page = json.load(page)
    for event in page["events"]: bo.on_event(event)          # the same door as a call: known numbers change nothing
    after = page["next"]
wait_for(lambda: bo.count("notebook WHERE state = 'done'") == 4)
print("After reading the board:", bo.count("notebook"), "lines,", bo.count("parcels"), "parcels")
