# Step 4: every tag has a deadline and a number.
import os, signal, sys, time
from step1 import Rack
from step2 import run
from step3 import kill_a

class TimedRack(Rack):
    DEADLINE = 1.0                                    # seconds

    def take(self, worker):
        now = time.time()
        self.db.execute("BEGIN IMMEDIATE")
        slip = self.db.execute("""SELECT id, job, tags + 1 FROM slips
            WHERE until < ? ORDER BY id LIMIT 1""", (now,)).fetchone()      # never taken, or overdue
        if slip:
            self.db.execute("UPDATE slips SET worker = ?, until = ?, tags = ? WHERE id = ?",
                            (worker, now + self.DEADLINE, slip[2], slip[0]))
        self.db.execute("COMMIT")
        return slip                                   # (1, "7001", 1): the last number is the tag

    def done(self, slip):                             # only the newest tag may throw the slip away
        return self.db.execute("DELETE FROM slips WHERE id = ? AND tags = ?",
                               (slip[0], slip[2])).rowcount == 1

def pause_a(a, start):
    time.sleep(start + 0.100 - time.time())
    os.kill(a.pid, signal.SIGSTOP)                    # A stands still, but it isn't dead
    print(f"{1000 * (time.time() - start):5.0f} ms  A falls asleep", flush=True)
    time.sleep(start + 1.050 - time.time())
    os.kill(a.pid, signal.SIGCONT)
    print(f"{1000 * (time.time() - start):5.0f} ms  A wakes up", flush=True)

if __name__ == "__main__":
    run(["7001", "7002"], 1.15, TimedRack, pause_a if "late" in sys.argv else kill_a)
