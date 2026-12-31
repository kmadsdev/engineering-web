"""How many gifts a second, if the sums and the place are saved after 1, 10, 46, 463 or 4,630 gifts?
Run: python3 bench.py. SQLite in a file, WAL, synchronous=FULL and fullfsync=1, so each commit waits for the drive."""
import json, os, random, sqlite3, statistics, tempfile, time
EVERY = (1, 10, 46, 463, 4630)
rng = random.Random(84)
log = [json.dumps({"id": f"gift-{n}", "town": rng.randrange(1000), "cents": rng.choice((10, 20, 50, 100))}) for n in range(20_000)]

def job(db, every, seconds, flush=1):
    db.execute(f"PRAGMA fullfsync={flush}")
    db.execute("DELETE FROM sums"); db.execute("UPDATE book SET place = 0")
    place, begin = 0, time.perf_counter()
    while time.perf_counter() - begin < seconds or place < 3 * every:
        part = {}
        for i in range(place, place + every):
            gift = json.loads(log[i % len(log)])
            part[gift["town"]] = part.get(gift["town"], 0) + gift["cents"]
        db.execute("BEGIN")
        db.executemany("INSERT INTO sums VALUES (?, ?) ON CONFLICT (town) DO UPDATE SET total = total + excluded.total", part.items())
        db.execute("UPDATE book SET place = ? WHERE place = ?", (place + every, place))
        db.execute("COMMIT")
        place += every
    spent = time.perf_counter() - begin
    assert db.execute("SELECT sum(total) FROM sums").fetchone()[0] == sum(json.loads(log[i % len(log)])["cents"] for i in range(place))
    return place / spent, spent / (place / every) * 1000

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        db = sqlite3.connect(os.path.join(folder, "job.db"), isolation_level=None)
        db.execute("PRAGMA journal_mode=WAL"); db.execute("PRAGMA synchronous=FULL")
        db.execute("CREATE TABLE sums (town INTEGER PRIMARY KEY, total INTEGER)")
        db.execute("CREATE TABLE book (place INTEGER)"); db.execute("INSERT INTO book VALUES (0)")
        runs = {n: [] for n in EVERY}
        calm = {n: [] for n in EVERY}
        for _ in range(5):                                   # the variants take turns
            for n in EVERY:
                runs[n].append(job(db, n, 0.6))
                calm[n].append(job(db, n, 0.15, flush=0))    # the control: the same, but nobody waits for the drive
        print("gifts per commit   gifts/s: median   lowest to highest   ms per commit   without the flush: gifts/s")
        for n in EVERY:
            speed = sorted(r[0] for r in runs[n])
            print(f"{n:16,} {speed[2]:17,.0f} {speed[0]:10,.0f} to {speed[4]:7,.0f} {statistics.median(r[1] for r in runs[n]):14.2f}"
                  f" {statistics.median(r[0] for r in calm[n]):27,.0f}")
