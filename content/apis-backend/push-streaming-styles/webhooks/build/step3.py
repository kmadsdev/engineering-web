"""Step 3: Bo's notebook. He writes the event down, says "got it", and packs the parcel afterwards."""
import json, os, sqlite3, sys, threading, time
from step1 import open_shop
from step2 import connect, new_db, order_paid, work

PACKING = 0.8                                                # seconds. Runa listens for 0.5

class Bo:
    """A shop with a notebook. The event's number is its key, so a second line with it is impossible."""
    def __init__(self, path, lose_first=False):
        self.path, self.lose_next, self.calls = path, lose_first, 0
        self.open().executescript("CREATE TABLE IF NOT EXISTS notebook (id TEXT PRIMARY KEY, body TEXT, state TEXT DEFAULT 'new');"
                                  "CREATE TABLE IF NOT EXISTS parcels (order_id TEXT);")
        threading.Thread(target=self.pack, daemon=True).start()

    def open(self): return connect(self.path)

    def on_event(self, event):
        self.calls += 1
        self.open().execute("INSERT OR IGNORE INTO notebook (id, body) VALUES (?, ?)", (event["id"], json.dumps(event)))
        if self.lose_next: self.lose_next = False; return None
        return 200                                           # only after the line is in the notebook

    def pack(self):
        """Runs beside the door. Parcel and "done" are one transaction."""
        db = self.open()
        while True:
            row = db.execute("SELECT id, body FROM notebook WHERE state = 'new' LIMIT 1").fetchone()
            if not row: time.sleep(0.01); continue
            time.sleep(PACKING)
            db.execute("BEGIN IMMEDIATE")
            db.execute("INSERT INTO parcels VALUES (?)", (json.loads(row[1])["data"]["order"],))
            db.execute("UPDATE notebook SET state = 'done' WHERE id = ?", (row[0],))
            db.execute("COMMIT")

    def count(self, what): return self.open().execute(f"SELECT count(*) FROM {what}").fetchone()[0]

def wait_for(what, limit=8):
    """Waits for a state, never for a fixed time."""
    end = time.time() + limit
    while not what():
        assert time.time() < end, "this never happened"
        time.sleep(0.01)

if __name__ == "__main__":
    folder, path = new_db(); db = connect(path)
    if sys.argv[1:] == ["first-work"]:                       # break it: pack first, answer afterwards
        parcels = []
        def on_event(event):
            time.sleep(PACKING); parcels.append(event["data"]["order"]); return 200
        shop = open_shop(on_event)
        print("Bo packs first and answers afterwards.")
    else:
        bo = Bo(os.path.join(folder.name, "bo.db"), lose_first=True)
        shop = open_shop(bo.on_event)
        print("Bo writes it down and answers. The first answer gets lost.")
    db.execute("INSERT INTO endpoints VALUES (1, 'Bo', ?)", (f"http://127.0.0.1:{shop.server_port}/orchard",))
    order_paid(db, "ord_7Q2M9KX4", "evt_5C8W2NTR")
    work(db)
    if sys.argv[1:] == ["first-work"]:
        wait_for(lambda: len(parcels) == 5)
        print("Parcels:", len(parcels), " and Orchard's slip says:", db.execute("SELECT state FROM deliveries").fetchone()[0])
    else:
        wait_for(lambda: bo.count("notebook WHERE state = 'done'") == 1)
        print(f"Calls: {bo.calls}  lines in the notebook: {bo.count('notebook')}  parcels: {bo.count('parcels')}")
