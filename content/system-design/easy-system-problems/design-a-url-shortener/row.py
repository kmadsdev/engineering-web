# What a link weighs in PostgreSQL 17, by name and by number. Run: python3 row.py   (makes and removes its own database)
import os, shutil, subprocess, tempfile

BIN = os.environ.get("PGBIN", "/opt/homebrew/opt/postgresql@17/bin")
home = tempfile.mkdtemp(prefix="pg", dir="/tmp")
run = lambda *a: subprocess.run([f"{BIN}/{a[0]}", *a[1:]], check=True, capture_output=True, text=True).stdout.strip()
sql = lambda q: run("psql", "-h", home, "-U", "ada", "-d", "postgres", "-qAtc", q)
ROWS, STEP = 1_000_000, 100_000
NAME = "translate(left(encode(sha256(i::text::bytea), 'base64'), 7), '+/', 'Aa')"
URL = "rpad('https://example.com/' || md5(i::text), 100, 'x')"

try:
    run("initdb", "-D", home, "-U", "ada", "--locale=C", "-E", "UTF8")
    run("pg_ctl", "-D", home, "-w", "-l", home + "/log", "-o", f"-c listen_addresses='' -k {home} -c max_wal_size=8GB", "start")
    sql("CREATE EXTENSION pgstattuple")
    print("PostgreSQL", sql("SHOW server_version"), "| 1 M links, address of 100 bytes")
    print("key                    table/row  index/row  index pages full  log/row for the last 100,000")
    in_order, ten_blocks = "i", "(i - 1) %% 10000, i"      # ten servers use up their blocks side by side
    for title, key, value, order in (("name, random text", "k text", NAME, in_order),
                                     ("number, one server", "k bigint", "i", in_order),
                                     ("number, ten servers", "k bigint", "i", ten_blocks)):
        early, late = (f"{key} PRIMARY KEY, ", "") if key == "k bigint" else ("", f", {key} PRIMARY KEY")
        sql(f"DROP TABLE IF EXISTS links; CREATE TABLE links ({early}owner bigint, created timestamptz, expires timestamptz, version int, state smallint{late}, url text)")
        add = f"INSERT INTO links (k, owner, created, expires, version, state, url) SELECT {value}, 7, now(), now(), 1, 1, {URL} FROM generate_series(%d, %d) i ORDER BY {order} ON CONFLICT DO NOTHING"
        for a in range(1, ROWS - STEP, STEP):            # the index grows while it's measured
            sql(add % (a, a + STEP - 1))
        sql("CHECKPOINT")
        before = sql("SELECT pg_current_wal_lsn()")
        sql(add % (ROWS - STEP + 1, ROWS))
        log = float(sql(f"SELECT pg_wal_lsn_diff(pg_current_wal_lsn(), '{before}')")) / STEP
        n = int(sql("SELECT count(*) FROM links"))
        table, index = (int(x) for x in sql("SELECT pg_table_size('links'), pg_relation_size('links_pkey')").split("|"))
        full = sql("SELECT avg_leaf_density FROM pgstatindex('links_pkey')")
        print(f"{title:22} {table / n:7.0f} B {index / n:8.1f} B {full:>14} % {log:15,.0f} B")
finally:
    subprocess.run([f"{BIN}/pg_ctl", "-D", home, "-m", "immediate", "stop"], capture_output=True)
    shutil.rmtree(home, ignore_errors=True)
