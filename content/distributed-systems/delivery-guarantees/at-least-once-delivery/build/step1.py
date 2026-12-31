# Step 1: a log, a bookmark, a stock, and a service that can die at a chosen moment.
import os, signal, sqlite3, subprocess, sys, tempfile

LOG = [(900, 7001), (901, 7002)]                     # offset, order. Each order takes one kettle

class Service:
    def __init__(self, folder, name="member", dies=""):
        self.path, self.name, self.dies = os.path.join(folder, "bookmark"), name, dies
        self.db = sqlite3.connect(os.path.join(folder, "shop.db"), isolation_level=None)
        self.db.execute("CREATE TABLE IF NOT EXISTS stock (product TEXT PRIMARY KEY, qty INT)")
        self.db.execute("INSERT OR IGNORE INTO stock VALUES ('kettle', 42)")

    def here(self, order, moment):                   # kill -9, if this is the chosen moment
        if self.dies == f"{order}:{moment}":
            print(f"  {self.name}: killed at {order}, moment '{moment}'", flush=True)
            os.kill(os.getpid(), signal.SIGKILL)

    def bookmark(self, offset=None):                 # a file of its own: not in the shop's database
        if offset is not None:
            with open(self.path + ".new", "w") as f:
                f.write(str(offset))
            os.replace(self.path + ".new", self.path)
        return int(open(self.path).read()) if os.path.exists(self.path) else LOG[0][0]

    def stock(self):
        return self.db.execute("SELECT qty FROM stock").fetchone()[0]

    def work(self, offset, order):
        self.db.execute("BEGIN IMMEDIATE")
        self.db.execute("UPDATE stock SET qty = qty - 1 WHERE product = 'kettle'")
        self.here(order, "inside")
        self.db.execute("COMMIT")

    def run(self):
        start = self.bookmark()
        for offset, order in LOG:
            if offset >= start:
                self.here(order, "before")
                self.work(offset, order)             # first the work ...
                print(f"  {self.name}: order {order} done, stock {self.stock()}", flush=True)
                self.here(order, "between")
                self.bookmark(offset + 1)            # ... then the tick
                self.here(order, "after")

class TickFirst(Service):
    def run(self):
        start = self.bookmark()
        for offset, order in LOG:
            if offset >= start:
                self.bookmark(offset + 1)            # first the tick, then the work
                self.here(order, "between")
                self.work(offset, order)
                print(f"  {self.name}: order {order} done, stock {self.stock()}", flush=True)

def play(service, dies="", show=True):
    """Member 1 runs as a process of its own and is killed. Member 2 goes on at the bookmark."""
    with tempfile.TemporaryDirectory() as folder:
        for name, moment in (("member 1", dies), ("member 2", "")):
            out = subprocess.run([sys.executable, sys.argv[0], "member", service.__name__, folder, name, moment],
                                 capture_output=True, text=True, timeout=20)
            if out.returncode not in (0, -signal.SIGKILL):
                raise SystemExit(out.stderr)
            if show:
                print(out.stdout, end="")
        return service(folder).stock()

def main(names, story):
    if sys.argv[1:2] == ["member"]:
        kind, folder, name, dies = sys.argv[2:6]
        names[kind](folder, name, dies).run()
    else:
        story()

def story():
    for service in (Service, TickFirst):
        print(f"{service.__name__}, killed between the two lines")
        print("  42 kettles, 2 orders, so 40 is right. The stock says", play(service, "7001:between"))

if __name__ == "__main__":
    main(globals(), story)
