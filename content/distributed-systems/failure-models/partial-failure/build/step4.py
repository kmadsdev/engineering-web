# Step 4: the client can die too. It writes "17 is open" into its own book before it sends anything.
import os
import sqlite3
import tempfile
from step1 import WORLDS, call
from step3 import NumberedBank

class PowerCut(Exception):
    pass

class Client:
    def __init__(self, path):                # the file outlives the program
        self.db = sqlite3.connect(path, isolation_level=None)
        self.db.execute("CREATE TABLE IF NOT EXISTS book (number INTEGER PRIMARY KEY, amount INTEGER, state TEXT)")

    def pay(self, bank, number, amount, world="fine", cut=None):
        if cut == "before the note":
            raise PowerCut
        self.db.execute("INSERT INTO book VALUES (?, ?, 'open')", (number, amount))
        if cut == "after the note":
            raise PowerCut
        self.send(bank, number, amount, world, cut)

    def send(self, bank, number, amount, world="fine", cut=None):
        answer = call(bank, world, amount, number)
        if cut == "after sending":
            raise PowerCut
        if answer is not None:               # silence leaves the line open
            self.db.execute("UPDATE book SET state = ? WHERE number = ?", (answer, number))

    def restart(self, bank, world="fine"):   # every open line is sent again, under its old number
        for number, amount in self.db.execute("SELECT number, amount FROM book WHERE state = 'open'").fetchall():
            self.send(bank, number, amount, world)

def run(folder, world, cut):
    path = os.path.join(folder, f"{world}-{cut}.db")
    bank, client = NumberedBank(), Client(path)
    try:
        client.pay(bank, 17, 100, world, cut)
    except PowerCut:
        pass
    client.db.close()                        # the program is gone, its file stays
    client = Client(path)
    client.restart(bank, world if cut == "after the note" else "fine")
    client.restart(bank)                     # its first call came after a restart, so that one may fail too
    line = client.db.execute("SELECT state FROM book WHERE number = 17").fetchone()
    client.db.close()
    return line[0] if line else "no line", bank.balance

if __name__ == "__main__":
    print(f"{'the client dies':18}{'the call':22}{'its book':10}balance")
    with tempfile.TemporaryDirectory() as folder:
        state, balance = run(folder, "fine", "before the note")
        print(f"{'before the note':18}{'none':22}{state:10}{balance}")
        assert (state, balance) == ("no line", 500)
        for cut in ("after the note", "after sending", "never"):
            for world, name in {"fine": "all is well", **WORLDS}.items():
                state, balance = run(folder, world, cut)
                assert (state, balance) == ("receipt", 400)
                if world in ("before", "after"):
                    print(f"{cut:18}{name:22}{state:10}{balance}")
