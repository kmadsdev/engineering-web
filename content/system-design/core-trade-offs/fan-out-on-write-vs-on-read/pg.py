"""One copy, one prepared list and one pulled feed in PostgreSQL 17. Makes its own throwaway server. Run it alone: python3 pg.py"""
import json, os, shutil, subprocess, sys, tempfile
BIN = os.environ.get("PGBIN", "/opt/homebrew/opt/postgresql@17/bin")
D = tempfile.mkdtemp(prefix="pg-ad07-")
def sql(text):
    r = subprocess.run([BIN + "/psql", "-U", "ada", "-h", D, "-X", "-q", "-A", "-t", "-v", "ON_ERROR_STOP=1", "postgres"], input=text, capture_output=True, text=True)
    if r.returncode: sys.exit(r.stderr)
    return r.stdout.strip()
SETUP = """
CREATE TABLE posts (author int, post bigint, PRIMARY KEY (author, post));
CREATE TABLE follows (reader int, author int, PRIMARY KEY (reader, author));
CREATE TABLE feed (reader int, post bigint, PRIMARY KEY (reader, post));
CREATE TABLE followers (author int, reader int, PRIMARY KEY (author, reader));
SELECT setseed(0.15);
INSERT INTO posts SELECT 1 + random() * 44999, i FROM generate_series(1, 900000) i;                       -- in the order of time
INSERT INTO feed SELECT 1 + random() * 19999, i FROM generate_series(1, 2000000) i;                       -- 100 entries per reader
INSERT INTO follows SELECT r, a FROM generate_series(1, 400) r, LATERAL (SELECT DISTINCT 1 + (random() * 44999 + r * 0)::int a FROM generate_series(1, 302)) x;
INSERT INTO followers SELECT a, f FROM generate_series(1, 1000) a, LATERAL (SELECT DISTINCT 1 + (random() * 19999 + a * 0)::int f FROM generate_series(1, 201)) x;
VACUUM (FREEZE, ANALYZE);"""
BOX = "SELECT post FROM feed WHERE reader = {r} ORDER BY post DESC LIMIT 20"
DOORS = "SELECT p.post FROM follows f, LATERAL (SELECT post FROM posts WHERE author = f.author ORDER BY post DESC LIMIT 20) p WHERE f.reader = {r} ORDER BY p.post DESC LIMIT 20"
def pages(query):
    plan = json.loads(sql(f"EXPLAIN (ANALYZE, BUFFERS, FORMAT JSON) {query}"))[0]["Plan"]
    return plan["Shared Hit Blocks"] + plan["Shared Read Blocks"]
def timed(body, n):                             # inside the server, the fastest of 7 rounds: the others were disturbed
    return float(sql(f"""CREATE TEMP TABLE t (s float); DO $$ DECLARE t0 timestamptz; BEGIN FOR k IN 1..7 LOOP t0 := clock_timestamp();
      FOR i IN 1..{n} LOOP {body} END LOOP; INSERT INTO t VALUES (extract(epoch FROM clock_timestamp() - t0)); END LOOP; END $$; SELECT min(s) FROM t;""")) / n * 1e6
try:
    subprocess.run([BIN + "/initdb", "-D", D + "/data", "-U", "ada", "--no-sync"], check=True, capture_output=True)
    subprocess.run([BIN + "/pg_ctl", "-D", D + "/data", "-l", D + "/log", "-w", "-o", f"-c listen_addresses='' -k {D} -c shared_buffers=1GB -c max_wal_size=8GB", "start"], check=True, capture_output=True)
    sql(SETUP)
    n = int(sql("SELECT count(*) FROM feed")); assert n == 2_000_000
    table, index = (int(x) for x in sql("SELECT pg_table_size('feed') || ' ' || pg_indexes_size('feed')").split())
    print(f"one entry: {table / n:.0f} bytes in the table + {index / n:.0f} in the index = {(table + index) / n:.0f}")
    box = timed("PERFORM post FROM feed WHERE reader = 1 + (i * 7919) % 20000 ORDER BY post DESC LIMIT 20;", 10000)
    doors = timed("PERFORM p.post FROM follows f, LATERAL (SELECT post FROM posts WHERE author = f.author ORDER BY post DESC LIMIT 20) p WHERE f.reader = i ORDER BY p.post DESC LIMIT 20;", 400)
    asked = float(sql("SELECT count(*) / 400.0 FROM follows"))
    print(f"prepared list: {box:8.0f} us, {pages(BOX.format(r=77)):5} pages")
    print(f"{asked:.0f} lists pulled:{doors:7.0f} us, {pages(DOORS.format(r=77)):5} pages = {doors / asked:.1f} us per list")
    copies = int(sql("SELECT count(*) FROM followers"))
    took = float(sql("""CREATE TEMP TABLE t (s float); DO $$ DECLARE t0 timestamptz; BEGIN FOR k IN 0..4 LOOP t0 := clock_timestamp(); FOR a IN k * 200 + 1 .. k * 200 + 200 LOOP
      INSERT INTO feed SELECT reader, 2000000 + a FROM followers WHERE author = a; COMMIT; END LOOP;
      INSERT INTO t VALUES (extract(epoch FROM clock_timestamp() - t0)); END LOOP; END $$; SELECT 5 * min(s) FROM t;"""))
    print(f"{copies / 1000:.0f} copies, committed: {took * 1000:.0f} us = {took * 1e6 / copies:.1f} us per copy")
finally:
    subprocess.run([BIN + "/pg_ctl", "-D", D + "/data", "-m", "immediate", "stop"], capture_output=True); shutil.rmtree(D, ignore_errors=True)
