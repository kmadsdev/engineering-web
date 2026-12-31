# A test prepares a transaction in March and forgets it. What happens to another table of the same database?
# 10,000 accounts, each round updates all of them once, then VACUUM cleans up.
# Run: python3 orphan.py          needs PostgreSQL 13 or later, about 10 s
import re, subprocess
import pg

def database(orphan):
    home = pg.start("max_prepared_transactions=10", "autovacuum=off", "fsync=off", "max_wal_size=4GB")
    db = pg.Conn(home)
    db.q("CREATE TABLE account (id int PRIMARY KEY, balance bigint, note char(60) DEFAULT ''); CREATE TABLE test (n int); "
         "INSERT INTO account SELECT i, 500, '' FROM generate_series(1, 10000) i")
    db.q("VACUUM account")
    if orphan:
        s = pg.Conn(home)
        s.q("BEGIN; INSERT INTO test VALUES (1); PREPARE TRANSACTION 'test-march'")
        s.cut()
    return home, db

def size(db):
    return int(db.one("SELECT pg_relation_size('account')")) / 1e6

def rounds(db, n):
    out = []
    for _ in range(n):
        db.q("UPDATE account SET balance = balance + 1")
        db.q("VACUUM account")
        out.append(size(db))
    return out

def pages(db):                                     # what a sum over all accounts has to read
    plan = "\n".join(r[0] for r in db.q("EXPLAIN (ANALYZE, BUFFERS, TIMING OFF, COSTS OFF) SELECT sum(balance) FROM account"))
    return sum(int(x) for x in re.findall(r"(?:hit|read)=(\d+)", plan.split("Planning")[0].split("Seq Scan")[1]))

if __name__ == "__main__":
    (_, clean), (home, dirty) = database(False), database(True)
    a, b = [size(clean)] + rounds(clean, 10), [size(dirty)] + rounds(dirty, 10)
    print("round              " + "".join(f"{i:6}" for i in range(11)))
    print("clean database, MB " + "".join(f"{x:6.1f}" for x in a))
    print("with an orphan, MB " + "".join(f"{x:6.1f}" for x in b))
    print(f"a sum over all accounts reads {pages(clean)} pages, and {pages(dirty)} with the orphan")
    r = subprocess.run([pg.BIN + "/psql", "-h", home, "-U", "postgres", "-c", "VACUUM VERBOSE account"], capture_output=True, text=True).stderr
    for line in r.splitlines()[:12]:
        if line.startswith(("tuples:", "removable")):
            print("VACUUM says:  " + line)
    print("the oldest promise is", dirty.one("SELECT max(age(transaction)) FROM pg_prepared_xacts"), "transactions old")
    dirty.q("ROLLBACK PREPARED 'test-march'")
    c = rounds(dirty, 10)
    print(f"after ROLLBACK PREPARED and 10 more rounds: {c[-1]:.1f} MB, a sum reads {pages(dirty)} pages")
    dirty.q("VACUUM FULL account")
    print(f"after VACUUM FULL: {size(dirty):.1f} MB, a sum reads {pages(dirty)} pages")
    for rate in (100, 265, 1000):
        days = [n / rate / 86400 for n in (200e6, 2 ** 31 - 40e6, 2 ** 31 - 3e6)]
        print(f"{rate:5} transactions a second: 200 million after {days[0]:5.1f} days, warnings after {days[1]:6.1f}, no more writes after {days[2]:6.1f}")
