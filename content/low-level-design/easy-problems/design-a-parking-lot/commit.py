"""What a safe commit costs: one row a time into SQLite, with and without the flush of the drive's own memory.
Run: python3 commit.py
On a Mac it moves to Homebrew's Python if there is one: Apple's own SQLite answers fullfsync=1 with a weaker flush."""
import os
import sqlite3
import statistics
import sys
import tempfile
import time

ROUNDS, PER_ROUND = 20, 25

HOMEBREW = "/opt/homebrew/bin/python3"

if __name__ == "__main__":
    if sys.platform == "darwin" and "/opt/homebrew" not in sys.base_prefix and os.path.exists(HOMEBREW):
        os.execv(HOMEBREW, [HOMEBREW, __file__])
    with tempfile.TemporaryDirectory() as folder:
        db = sqlite3.connect(os.path.join(folder, "garage.db"), isolation_level=None)
        db.execute("PRAGMA journal_mode=WAL")
        db.execute("PRAGMA synchronous=FULL")
        db.execute("CREATE TABLE stay (ticket INTEGER PRIMARY KEY, spot TEXT, gate INTEGER, entered INTEGER)")
        times = {1: [], 0: []}
        for _ in range(ROUNDS):
            for full in times:                             # the two settings take turns
                db.execute(f"PRAGMA fullfsync={full}")
                for n in range(PER_ROUND):
                    start = time.perf_counter()
                    db.execute("INSERT INTO stay (spot, gate, entered) VALUES ('L2-117', 0, 0)")
                    times[full].append((time.perf_counter() - start) * 1000)
        print("SQLite", sqlite3.sqlite_version)
        for full, name in ((1, "flushed to the drive"), (0, "handed to the drive")):
            print(f"one commit, {name:21} fullfsync={full}: median {statistics.median(times[full]):.2f} ms")
        median = statistics.median(times[1])
        commits = 0.4 * 2 + 0.3 * 3                        # two for each car in, three for each car out, at full gates
        print(f"{commits:.1f} commits a second keep the disk busy {commits * median / 10:.1f} % of the time")
        print(f"one lock with the commit inside: {1000 / median:.0f} a second, {1000 / median / commits:.0f} times the need")
