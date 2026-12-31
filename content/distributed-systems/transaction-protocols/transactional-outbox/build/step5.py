# Step 5: a real database doesn't tell which numbers are open, only which is the oldest open transaction.
import sys

class Database:                                 # what PostgreSQL does with its two counters, in memory
    def __init__(self):
        self.next_xid, self.next_id, self.open, self.outbox = 830, 7001, {}, []

    def begin(self):                            # the first write gives a transaction its xid
        xid, self.next_xid = self.next_xid, self.next_xid + 1
        self.open[xid] = []
        return xid

    def write_event(self, xid):                 # the number is drawn now, the row can be seen after the commit
        self.open[xid].append((xid, self.next_id))
        self.next_id += 1

    def commit(self, xid):
        self.outbox += self.open.pop(xid)

    def finished(self):                         # the rows of all transactions below the oldest open one
        oldest = min(self.open, default=self.next_xid)
        return [row for row in self.outbox if row[0] < oldest]

def look(db, way, bookmark):
    if way == "id":
        rows = sorted((r for r in db.finished() if r[1] > bookmark[1]), key=lambda r: r[1])
    else:
        rows = sorted(r for r in db.finished() if r > bookmark)
    return rows, (rows[-1] if rows else bookmark)

if __name__ == "__main__":
    way = sys.argv[1] if len(sys.argv) > 1 else "id"
    if way not in ("id", "pair"):
        sys.exit("one of: id, pair")
    db, bookmark, got = Database(), (0, 7000), []
    x = db.begin()                              # X writes something else first
    y = db.begin(); db.write_event(y)           # Y draws 7001 and stays open
    db.write_event(x); db.commit(x)             # X draws 7002 and commits
    for time in ("first look ", "second look"):
        rows, bookmark = look(db, way, bookmark)
        got += [i for _, i in rows]
        print(f"  {time}: (xid, id) = {rows}")
        if y in db.open:
            db.commit(y)
    assert sorted(got) == {"id": [7002], "pair": [7001, 7002]}[way]
    print("  read in the end:", got)
