# Opening a feed: read the tray, or ask everybody? Measured in SQLite, in memory. Run: python3 bench.py
import random, sqlite3, statistics, time
db = sqlite3.connect(":memory:")
db.executescript("""CREATE TABLE post(id INTEGER PRIMARY KEY, author INT, text TEXT);
CREATE INDEX by_author ON post(author, id); CREATE TABLE tray(who INT PRIMARY KEY, notes TEXT);""")
r = random.Random(5)
db.executemany("INSERT INTO post(author, text) VALUES(?, ?)", ((r.randrange(20_000), "x" * 280) for _ in range(400_000)))

def fill_in(ids):
    return db.execute(f"SELECT * FROM post WHERE id IN ({','.join('?' * len(ids))})", ids).fetchall()
def ask(people):
    ids = [i for a in people for (i,) in db.execute("SELECT id FROM post WHERE author = ? ORDER BY id DESC LIMIT 20", (a,))]
    return fill_in(sorted(ids, reverse=True)[:20])
def tray(who):
    return fill_in(db.execute("SELECT notes FROM tray WHERE who = ?", (who,)).fetchone()[0].split(",")[:20])

print("followed   tray, ms   ask everybody, ms")
for n in (10, 30, 100, 300, 1000):
    people = r.sample(range(20_000), n)
    ids = [i for a in people for (i,) in db.execute("SELECT id FROM post WHERE author = ? ORDER BY id DESC LIMIT 20", (a,))]
    db.execute("INSERT INTO tray VALUES(?, ?)", (n, ",".join(map(str, sorted(ids, reverse=True)[:800]))))
    times = []
    for f, arg in ((tray, n), (ask, people)):
        t = []
        for _ in range(200):
            a = time.perf_counter(); f(arg); t.append((time.perf_counter() - a) * 1000)
        times.append(statistics.median(t))
    assert sorted(x[0] for x in tray(n)) == sorted(x[0] for x in ask(people))
    print(f"{n:6,} {times[0]:10.3f} {times[1]:14.3f}")
