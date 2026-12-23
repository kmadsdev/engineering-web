"""Break it: the checkpoint is saved apart from the row, and the program dies in between. Or two copies of it run at once.
python3 break.py apart | together | first | twins        The child ends itself at the chosen place, so nothing depends on the clock."""
import json, os, sqlite3, subprocess, sys, tempfile
from step1 import open_book, place
from step2 import reached

SEASON = """CREATE TABLE season (customer_id INTEGER PRIMARY KEY, orders INTEGER, spent_cents INTEGER);
CREATE TABLE checkpoint (board TEXT PRIMARY KEY, seq INTEGER); INSERT INTO checkpoint VALUES ('season', 0);"""

def count_up(db, mode, die_at=None, meanwhile=None):            # the board at the beer stand: it adds instead of writing a value
    news = db.execute("SELECT * FROM events WHERE seq > ? ORDER BY seq", (reached(db, "season"),)).fetchall()
    if meanwhile: meanwhile()                                   # here a second copy of this program gets its turn
    for seq, _, _, facts in news:
        f = json.loads(facts)
        stroke = ("""INSERT INTO season VALUES (?, 1, ?) ON CONFLICT (customer_id) DO UPDATE
            SET orders = orders + 1, spent_cents = spent_cents + excluded.spent_cents""", (f["customer_id"], f["total_cents"]))
        note = ("UPDATE checkpoint SET seq = ? WHERE board = 'season'", (seq,))
        one, two = (note, stroke) if mode == "first" else (stroke, note)
        db.execute("BEGIN IMMEDIATE")                           # IMMEDIATE: from here on nobody else can write
        if mode == "locked" and reached(db, "season") >= seq:   # the other copy has done this line already
            db.execute("ROLLBACK")
            continue
        db.execute(*one)
        if mode in ("apart", "first"):
            db.execute("COMMIT")
            db.execute("BEGIN IMMEDIATE")
        if seq == die_at: os._exit(1)                           # the program ends between the two saves
        db.execute(*two)
        db.execute("COMMIT")

def crashes(db, path, mode):
    for line in (3, 6, 9):                                      # three crashes, a new start after each
        subprocess.run([sys.executable, __file__, mode, path, str(line)])
        print(f"died at line {line}: board shows {db.execute('SELECT orders FROM season').fetchone()[0]} orders, checkpoint {reached(db, 'season')}")
    count_up(db, mode)
    shown = db.execute("SELECT orders, spent_cents FROM season").fetchone()
    wrong = f"missing: {10 - shown[0]}" if shown[0] < 10 else f"counted twice: {shown[0] - 10}"
    print(f"in the end: board {shown[0]} orders and {shown[1] / 100:.2f}, book 10 orders and 100.00, {wrong}")
    assert shown[0] == {"together": 10, "apart": 13, "first": 7}[mode]

def twins(db, path):
    other = sqlite3.connect(path, isolation_level=None)
    for mode, name, expected in (("together", "read before the transaction", 20), ("locked", "read again inside it", 10)):
        db.executescript("DELETE FROM season; UPDATE checkpoint SET seq = 0;")
        count_up(db, mode, meanwhile=lambda: count_up(other, mode))
        shown = db.execute("SELECT orders FROM season").fetchone()[0]
        print(f"two copies, checkpoint {name}: board {shown} orders, book 10")
        assert shown == expected
    other.close()

if __name__ == "__main__":
    mode = sys.argv[1]
    if len(sys.argv) > 2:                                       # the child: open the file, count, die at the given line
        count_up(sqlite3.connect(sys.argv[2], isolation_level=None), mode, int(sys.argv[3]))
        sys.exit()
    with tempfile.TemporaryDirectory() as d:
        db = open_book(d + "/shop.db")
        db.executescript(SEASON)
        for i in range(1, 11): place(db, i, 88213, 1000, [88])
        twins(db, d + "/shop.db") if mode == "twins" else crashes(db, d + "/shop.db", mode)
