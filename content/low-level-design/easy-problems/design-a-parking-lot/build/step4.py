# Step 4: the garage on disk. The program is killed at nine places, and Thabo still parks, pays and gets out.
import json
import os
import sqlite3
import subprocess
import sys
import tempfile

from step1 import Garage
from step3 import GRACE, TARIFF, fee

TABLES = """
CREATE TABLE IF NOT EXISTS stay (ticket INTEGER PRIMARY KEY, spot TEXT NOT NULL, gate INTEGER NOT NULL,
    plate TEXT NOT NULL, entered INTEGER NOT NULL, tariff TEXT NOT NULL, paid INTEGER NOT NULL DEFAULT 0,
    state TEXT NOT NULL CHECK (state IN ('HELD', 'INSIDE', 'LEAVING', 'LEFT', 'VOID')));
CREATE UNIQUE INDEX IF NOT EXISTS one_car_per_spot ON stay(spot) WHERE state IN ('HELD', 'INSIDE');
CREATE TABLE IF NOT EXISTS payment (id TEXT PRIMARY KEY, ticket INTEGER NOT NULL, cents INTEGER NOT NULL);"""

KILL_AT = ""                                               # the name of one place, or nothing


def place(name):
    if name == KILL_AT:
        os._exit(9)                                        # no clean-up, no goodbye, as when the power fails


def act(text):
    print(text, flush=True)                                # what the world sees: paper, answer, barrier


def open_garage(path):
    db = sqlite3.connect(path, isolation_level=None)
    db.execute("PRAGMA journal_mode=WAL")                  # a commit appends to one file and flushes once
    db.execute("PRAGMA synchronous=FULL")                  # a commit waits for the disk
    db.execute("PRAGMA fullfsync=1")                       # on a Mac: not only handed to the drive
    db.executescript(TABLES)
    return db


def button(db, gate, plate, now, size=1, permit=0):
    db.execute("BEGIN IMMEDIATE")                          # from here on nobody else writes
    held = db.execute("SELECT ticket, spot FROM stay WHERE gate = ? AND state = 'HELD' AND plate = ?", (gate, plate)).fetchone()
    if held is None:                                       # else this car pressed again: print the same ticket
        drove_in(db, gate)                                 # another car's ticket still waits here? Then that car is in
        taken = {row[0] for row in db.execute("SELECT spot FROM stay WHERE state IN ('HELD', 'INSIDE')")}
        board = Garage()                                   # step 1's board, without the tags that are out
        board.free = {n for n, spot in enumerate(board.spots) if spot[0] not in taken}
        best = board.find(size, permit)
        if best is None:
            db.execute("COMMIT")
            return act("full")
        spot = board.spots[best][0]
        ticket = db.execute("INSERT INTO stay (spot, gate, plate, entered, tariff, state) VALUES (?, ?, ?, ?, ?, 'HELD')",
                            (spot, gate, plate, now, json.dumps(TARIFF))).lastrowid
        held = ticket, spot
    place("claim, before the commit")
    db.execute("COMMIT")
    place("claim on disk, before the paper")
    act("paper %d %s" % held)
    place("paper printed, before the car is in")


def drove_in(db, gate):
    db.execute("UPDATE stay SET state = 'INSIDE' WHERE gate = ? AND state = 'HELD'", (gate,))


def backed_out(db, gate):
    db.execute("UPDATE stay SET state = 'VOID' WHERE gate = ? AND state = 'HELD'", (gate,))


def pay(db, payment, ticket, cents):
    db.execute("BEGIN IMMEDIATE")
    seen = db.execute("SELECT ticket, cents FROM payment WHERE id = ?", (payment,)).fetchone()
    inside = db.execute("SELECT 1 FROM stay WHERE ticket = ? AND state IN ('HELD', 'INSIDE')", (ticket,)).fetchone()
    if seen is None and inside and cents > 0:
        db.execute("INSERT INTO payment VALUES (?, ?, ?)", (payment, ticket, cents))
        place("payment, between its two rows")
        db.execute("UPDATE stay SET paid = paid + ? WHERE ticket = ?", (cents, ticket))
        seen = ticket, cents
    place("payment, before the commit")
    db.execute("COMMIT")
    place("payment on disk, before the answer")
    act("counted" if seen == (ticket, cents) else "give the money back")


def leave(db, gate, ticket, now):
    db.execute("BEGIN IMMEDIATE")
    row = db.execute("SELECT state, gate, entered, tariff, paid FROM stay WHERE ticket = ?", (ticket,)).fetchone()
    if row and row[0] in ("HELD", "INSIDE") and fee(row[2], now - GRACE, json.loads(row[3])) <= row[4]:
        db.execute("UPDATE stay SET state = 'LEAVING', gate = ? WHERE ticket = ?", (gate, ticket))
        row = "LEAVING", gate
    place("exit, before the commit")
    db.execute("COMMIT")
    place("exit on disk, before the barrier")
    act("barrier up" if row and row[:2] == ("LEAVING", gate) else "barrier stays down")
    place("barrier up, before the car is out")


def drove_out(db, gate):
    db.execute("UPDATE stay SET state = 'LEFT' WHERE gate = ? AND state = 'LEAVING'", (gate,))


CALLS = {"button": button, "drove_in": drove_in, "backed_out": backed_out, "pay": pay, "leave": leave, "drove_out": drove_out}


def ask(path, kill_at, call, *values):
    """Start the garage's program for one call. A killed one is started again, and the person repeats the call."""
    seen = []
    for name in (kill_at, kill_at, ""):                    # killed twice at the same place, then left alone
        run = subprocess.run([sys.executable, __file__, "call", path, name, call, *map(str, values)], stdout=subprocess.PIPE, text=True)
        seen += run.stdout.splitlines()
        if run.returncode == 0:
            return seen
        assert run.returncode == 9, "the program failed by itself"


def evening(kill_at):
    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, "garage.db")
        papers = ask(path, kill_at, "button", 0, "THABO", 0)
        ticket, spot = papers[-1].split()[1:]              # the sensor's word that he is in gets lost as well
        other = ask(path, "", "button", 0, "BILAL", 60)[0].split()[2]
        assert other != spot
        answers = ask(path, kill_at, "pay", "p1", ticket, 800)
        barrier = ask(path, kill_at, "leave", 4, ticket, 7200)
        ask(path, "", "drove_out", 4)
        db = open_garage(path)
        paid, state = db.execute("SELECT paid, state FROM stay").fetchone()
        tickets, = db.execute("SELECT count(*) FROM stay").fetchone()
        db.close()
        assert len(set(papers)) == 1 and tickets == 2 and set(answers) == {"counted"} and set(barrier) == {"barrier up"}
        assert (paid, state) == (800, "LEFT")
        return len(papers), paid, spot, other


def borders():
    """A driver who changes his mind, and a garage without a free spot."""
    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, "garage.db")
        first = ask(path, "", "button", 0, "THABO", 0)
        ask(path, "", "backed_out", 0)
        print("backs out, comes back an hour later:", *first, "->", *ask(path, "", "button", 0, "THABO", 3600))
        db, board, cars = open_garage(path), Garage(), 0
        db.execute("BEGIN")
        for name, size, permit in board.spots:             # a car on every other spot that it may use
            if size >= 1 and not permit and name != "L1-28":
                db.execute("INSERT INTO stay (spot, gate, plate, entered, tariff, state) VALUES (?, 1, ?, 0, '[0]', 'INSIDE')", (name, name))
                cars += 1
        db.execute("COMMIT")
        db.close()
        print(f"after {cars + 1} cars:", *ask(path, "", "button", 2, "BILAL", 7200), "/ with a permit:", *ask(path, "", "button", 2, "FEMI", 7200, 1, 1))


PLACES = ("claim, before the commit", "claim on disk, before the paper", "paper printed, before the car is in",
          "payment, between its two rows", "payment, before the commit", "payment on disk, before the answer",
          "exit, before the commit", "exit on disk, before the barrier", "barrier up, before the car is out")

if __name__ == "__main__":
    if sys.argv[1:2] == ["call"]:
        path, KILL_AT, call = sys.argv[2:5]
        CALLS[call](open_garage(path), *[int(v) if v.lstrip("-").isdecimal() else v for v in sys.argv[5:]])
    else:
        print("killed twice at                        papers  cents  Thabo          Bilal, a minute later")
        for name in PLACES:
            papers, cents, spot, other = evening(name)
            print(f"{name:39}{papers:5}{cents:7}  {spot}, is out  {other}")
        borders()
