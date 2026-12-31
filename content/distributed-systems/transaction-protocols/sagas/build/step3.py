# Step 3: a log on disk. Without words it shows trip 311 with a power cut. Or: step3.py FOLDER TRIP [no] [back] [die=N]
#   no: the flight is full.  back: a restarted trip turns around if it still can.  die=N: power cut at point N
import os
import re
import sqlite3
import subprocess
import sys
import tempfile

PLAN = ["hotel", "card", "flight", "email"]
PIVOT = "flight"                            # its yes can't be taken back

class Point:                                # counts the places at which the power may fail
    left = 0
    def __call__(self):
        self.left -= 1
        if self.left == 0:
            os._exit(9)
point = Point()

def database(folder, name, table):
    db = sqlite3.connect(os.path.join(folder, name + ".db"), isolation_level=None)
    db.execute("CREATE TABLE IF NOT EXISTS " + table)
    return db

class Company:                              # each one has a database of its own
    def __init__(self, folder, name, says_no=False):
        self.name, self.says_no = name, says_no
        self.db = database(folder, name, "work (key TEXT PRIMARY KEY, state TEXT)")

    def do(self, key):
        if self.says_no:
            return "no"
        self.db.execute("INSERT INTO work VALUES (?, 'done') ON CONFLICT DO NOTHING", (key,))
        point()
        return "yes"

    def undo(self, key):
        self.db.execute("UPDATE work SET state = 'undone' WHERE key = ?", (key,))
        point()
        return "undone"

class Saga:
    open_notes = ("call", "yes", "undo")    # "call" without an answer is undone too: it may have happened

    def __init__(self, folder, trip, companies):
        self.trip, self.companies = trip, {c.name: c for c in companies}
        self.db = database(folder, "saga", "log (trip INT, n INT, step TEXT, note TEXT, PRIMARY KEY (trip, n))")
        self.log = self.db.execute("SELECT step, note FROM log WHERE trip = ? ORDER BY n", (trip,)).fetchall()

    def write(self, step, note):            # a second engine for this trip would use the same n, and fail here
        self.db.execute("INSERT INTO log VALUES (?, ?, ?, ?)", (self.trip, len(self.log) + 1, step, note))
        self.log.append((step, note))
        point()

    def last(self, step):
        return next((note for s, note in reversed(self.log) if s == step), None)

    def call(self, step, before, action):
        self.write(step, before)            # first the note, then the call
        answer = action(f"trip-{self.trip}/{step}")
        self.write(step, answer)
        return answer

    def run(self, turn=False):
        if self.last("trip") in ("finished", "undone"):
            return self.last("trip")
        if not self.log:
            self.write("trip", "begin")
        elif turn and self.last(PIVOT) is None and self.last("trip") == "begin":
            self.write("trip", "back")
        if self.last("trip") == "begin":
            for step in PLAN:
                if self.last(step) == "yes":
                    continue
                if self.last(step) == "no" or self.call(step, "call", self.companies[step].do) == "no":
                    self.write("trip", "back")
                    break
            else:
                self.write("trip", "finished")
                return "finished"
        for step in reversed(PLAN):
            if self.last(step) in self.open_notes:
                self.give_back(step)
        return self.close()

    def give_back(self, step):
        self.call(step, "undo", self.companies[step].undo)

    def close(self):
        self.write("trip", "undone")
        return "undone"

def main(Company=Company, Saga=Saga):
    words = sys.argv[1:]
    if len(words) < 2 or not re.fullmatch("[0-9]{1,9}", words[1]) or not all(re.fullmatch("no|back|die=[0-9]{1,3}", w) for w in words[2:]):
        sys.exit("usage: FOLDER TRIP [no] [back] [die=N]")
    os.makedirs(words[0], exist_ok=True)
    companies = [Company(words[0], name, name == "flight" and "no" in words) for name in PLAN]
    point.left = next((int(w[4:]) for w in words if w.startswith("die=")), 0)
    print("  trip", words[1], Saga(words[0], int(words[1]), companies).run("back" in words))

def demo(script, *lives):                   # starts the script once per life, and prints its log after each
    with tempfile.TemporaryDirectory() as folder:
        for number, words in enumerate(lives, 1):
            print(f"start {number}:", *words)
            print(subprocess.run([sys.executable, script, folder, "311", *words], stdout=subprocess.PIPE, text=True).stdout, end="")
            db = sqlite3.connect(os.path.join(folder, "saga.db"))
            print("  log:", ", ".join(f"{n} {step} {note}" for n, step, note in db.execute("SELECT n, step, note FROM log ORDER BY n")))
            db.close()
        for name in PLAN:
            db = sqlite3.connect(os.path.join(folder, name + ".db"))
            print(f"  book of {name:7}", *[" ".join(row) for row in db.execute("SELECT key, state FROM work")] or ["empty"])
            db.close()

if __name__ == "__main__":
    main() if len(sys.argv) > 1 else demo(__file__, ["no", "die=6"], ["no"])
