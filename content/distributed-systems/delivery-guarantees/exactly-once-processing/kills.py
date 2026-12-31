"""Four ways to save a sum and a place, and a real kill (SIGKILL) at a random moment. Run: python3 kills.py
A worker counts 1,500 gifts, ten per save, 0.1 ms of work each. It's killed once, then another one finishes the rest."""
import os, random, sqlite3, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor
WAYS, RUNS, GIFTS = ("place, then sum", "sum, then place", "names, then place", "one transaction"), 150, 1500

def worker(path, way, work=0.001):
    db = sqlite3.connect(path, isolation_level=None, timeout=20)
    place = db.execute("SELECT place FROM book").fetchone()[0]
    def save_sum():
        db.execute("UPDATE sums SET total = total + 10")
    def save_place():
        db.execute("UPDATE book SET place = ?", (place + 10,))
    def save_with_names():
        db.execute("BEGIN")
        for name in range(place, place + 10):
            if db.execute("INSERT OR IGNORE INTO seen VALUES (?)", (name,)).rowcount:
                db.execute("UPDATE sums SET total = total + 1")
        db.execute("COMMIT")
    while place < GIFTS:
        end = time.perf_counter() + work
        while time.perf_counter() < end:
            pass
        if way == 0: save_place(); save_sum()
        if way == 1: save_sum(); save_place()
        if way == 2: save_with_names(); save_place()
        if way == 3: db.execute("BEGIN"); save_sum(); save_place(); db.execute("COMMIT")
        place += 10

def one(job):
    way, moment, wait = job
    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, "w.db")
        db = sqlite3.connect(path, isolation_level=None)
        db.executescript("PRAGMA journal_mode=WAL; CREATE TABLE sums (total INT); INSERT INTO sums VALUES (0);"
                         "CREATE TABLE book (place INT); INSERT INTO book VALUES (0); CREATE TABLE seen (name INTEGER PRIMARY KEY);")
        child = subprocess.Popen([sys.executable, __file__, "worker", path, str(way)])
        try:
            while db.execute("SELECT place FROM book").fetchone()[0] < 10 + moment * (GIFTS - 100):
                if child.poll() is not None:
                    sys.exit("the worker was done before the kill")
                time.sleep(0.0005)
            time.sleep(wait)                                 # anywhere in the next rounds, not right after a save
        finally:
            child.kill(); child.wait()
        worker(path, way, work=0)
        total = db.execute("SELECT total FROM sums").fetchone()[0]
        db.close()
        return total - GIFTS

if __name__ == "__main__":
    if sys.argv[1:2] == ["worker"]:
        worker(sys.argv[2], int(sys.argv[3])); sys.exit()
    rng = random.Random(84)
    with ThreadPoolExecutor(6) as pool:
        for way, title in enumerate(WAYS):
            off = list(pool.map(one, [(way, rng.random(), rng.random() * 0.004) for _ in range(RUNS)]))
            print(f"{title:18} {RUNS} kills   too few: {sum(o < 0 for o in off):3}   too many: {sum(o > 0 for o in off):3}   off by {min(off):+} to {max(off):+} gifts")
            assert way < 2 or not any(off)
