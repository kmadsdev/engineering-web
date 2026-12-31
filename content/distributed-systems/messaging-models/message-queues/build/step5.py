# Step 5: a job that fails gets a pause, and after three tags it goes onto the shelf.
import time
from step1 import new_rack
from step4 import TimedRack

class ShelfRack(TimedRack):
    LIMIT = 3

    def __init__(self, file="rack.db"):
        super().__init__(file)
        self.db.execute("CREATE TABLE IF NOT EXISTS shelf (job TEXT, tags INTEGER)")

    def take(self, worker):
        full = (time.time(), self.LIMIT)              # overdue, and it had its three tags
        self.db.execute("BEGIN IMMEDIATE")
        self.db.execute("INSERT INTO shelf SELECT job, tags FROM slips WHERE until < ? AND tags >= ?", full)
        self.db.execute("DELETE FROM slips WHERE until < ? AND tags >= ?", full)
        self.db.execute("COMMIT")
        return super().take(worker)

    def give_back(self, slip):                        # "I can't do it": free again after a pause
        self.db.execute("UPDATE slips SET worker = NULL, until = ? WHERE id = ? AND tags = ?",
                        (time.time() + 0.1 * 2 ** slip[2], slip[0], slip[2]))

if __name__ == "__main__":
    rack = new_rack(ShelfRack)
    for job in ("7003 without an address", "7004"):
        rack.put(job)
    start = time.time()
    while rack.show() != "empty":
        slip = rack.take("A")
        if not slip:
            time.sleep(0.01)
            continue
        good = "without" not in slip[1]
        rack.done(slip) if good else rack.give_back(slip)
        print(f"{time.time() - start:.1f} s  tag {slip[2]} on {slip[1]}: {'done' if good else 'failed'}")
    print("shelf:", rack.db.execute("SELECT * FROM shelf").fetchall())
