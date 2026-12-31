# Step 1: put a slip into the rack, take it, throw it away.
import os, sqlite3, time

class Rack:
    def __init__(self, file="rack.db"):
        self.db = sqlite3.connect(file, timeout=10, isolation_level=None)
        self.db.execute("""CREATE TABLE IF NOT EXISTS slips (id INTEGER PRIMARY KEY,
            job TEXT, worker TEXT, until REAL DEFAULT 0, tags INTEGER DEFAULT 0)""")

    def put(self, job):
        self.db.execute("INSERT INTO slips (job) VALUES (?)", (job,))    # saved when this returns

    def take(self, worker):
        self.db.execute("BEGIN IMMEDIATE")            # from here on nobody else may change the file
        slip = self.db.execute("SELECT id, job FROM slips WHERE worker IS NULL ORDER BY id LIMIT 1").fetchone()
        if slip:
            self.db.execute("UPDATE slips SET worker = ? WHERE id = ?", (worker, slip[0]))
        self.db.execute("COMMIT")
        return slip                                   # (1, "7001"), or None if nothing is ready

    def done(self, slip):
        return self.db.execute("DELETE FROM slips WHERE id = ?", (slip[0],)).rowcount == 1

    def show(self):
        rows = self.db.execute("SELECT job, worker FROM slips ORDER BY id").fetchall()
        return ", ".join(f"{job} {'taken by ' + worker if worker else 'ready'}" for job, worker in rows) or "empty"

def new_rack(kind=Rack, file="rack.db"):              # every run starts with an empty rack
    if os.path.exists(file):
        os.remove(file)
    return kind(file)

if __name__ == "__main__":
    rack = new_rack()
    for job in ("7001", "7002"):
        rack.put(job)
    print("put  :", rack.show())
    slip = rack.take("A")
    print("take :", rack.show())
    rack.done(slip)
    print("done :", rack.show())
