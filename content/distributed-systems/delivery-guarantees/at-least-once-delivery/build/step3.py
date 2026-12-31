# Step 3: the line on the saucer. The product page copies a number that the stock service has counted.
from step2 import *

SAYS = {7001: (41, 9), 7002: (40, 10)}               # what the stock service announces: pieces left, version

class State(Service):                                # "it is 41"
    def work(self, offset, order):
        self.db.execute("UPDATE stock SET qty = ?", (SAYS[order][0],))

class Versioned(Service):                            # "it is 41 as of version 9"
    def __init__(self, *args):
        super().__init__(*args)
        self.db.execute("CREATE TABLE IF NOT EXISTS seen (product TEXT PRIMARY KEY, version INT)")
        self.db.execute("INSERT OR IGNORE INTO seen VALUES ('kettle', 8)")

    def work(self, offset, order):
        left, version = SAYS[order]
        self.db.execute("BEGIN IMMEDIATE")
        newer = self.db.execute("UPDATE seen SET version = ? WHERE version < ?", (version, version)).rowcount
        if newer:                                    # 0 = an old slip
            self.db.execute("UPDATE stock SET qty = ?", (left,))
        self.here(order, "inside")
        self.db.execute("COMMIT")

def feed(service, orders):
    """Hand these orders to one member, in this sequence, and note the stock after each."""
    with tempfile.TemporaryDirectory() as folder:
        member, stocks = service(folder), []
        for order in orders:
            member.work(None, order)
            stocks.append(member.stock())
        member.db.close()
        return stocks

def story():
    print("            7001  7002  7001 again, late")
    for service in (Service, State, Versioned):
        print(f"{service.__name__:10}" + "".join(f"{stock:6}" for stock in feed(service, (7001, 7002, 7001))))

if __name__ == "__main__":
    main(globals(), story)
