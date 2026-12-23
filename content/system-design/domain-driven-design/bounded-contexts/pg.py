"""Walls between contexts inside one PostgreSQL 17: python3 pg.py. Makes its own server in a temporary folder."""
import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

BIN = Path(os.environ.get("PGBIN", "/opt/homebrew/opt/postgresql@17/bin"))
STEPS = """
-- one table for all
CREATE TABLE orders (number bigint PRIMARY KEY, total_cents int NOT NULL, weight_g int NOT NULL);
INSERT INTO orders VALUES (8412908, 5000, NULL);
-- Books reaches over the wall
CREATE SCHEMA buying; CREATE SCHEMA books; CREATE ROLE books_app;
CREATE TABLE buying.orders (number bigint PRIMARY KEY, total_cents int NOT NULL);
INSERT INTO buying.orders VALUES (8412907, 7900), (8412908, 5000);
GRANT USAGE ON SCHEMA buying TO books_app;
SET ROLE books_app;
SELECT * FROM buying.orders;
-- Books reads what Buying hands out
RESET ROLE;
CREATE VIEW buying.placed_orders AS SELECT number, total_cents FROM buying.orders;
GRANT SELECT ON buying.placed_orders TO books_app;
ALTER TABLE buying.orders RENAME COLUMN total_cents TO gross_cents;
SET ROLE books_app;
SELECT * FROM buying.placed_orders ORDER BY number;
-- what the view forbids Buying
RESET ROLE;
ALTER TABLE buying.orders ALTER COLUMN gross_cents TYPE bigint;
-- a view that asks for the rights of its reader
ALTER VIEW buying.placed_orders SET (security_invoker = true);
SET ROLE books_app;
SELECT * FROM buying.placed_orders;
"""
base = Path(tempfile.mkdtemp(prefix="ctx", dir="/tmp"))
run = lambda *a: subprocess.run([str(x) for x in a], capture_output=True, text=True, env={**os.environ, "LC_ALL": "C"})
try:
    run(BIN / "initdb", "-D", base / "d", "-A", "trust", "-U", "postgres", "--no-sync").check_returncode()
    run(BIN / "pg_ctl", "-D", base / "d", "-w", "-l", base / "log", "-o", f"-c listen_addresses='' -k {base}", "start").check_returncode()
    psql = subprocess.Popen([str(BIN / "psql"), "-h", str(base), "-U", "postgres", "-X", "-q", "-P", "footer=off"], text=True,
                            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    out = psql.communicate("\\set VERBOSITY terse\n" + re.sub("(?m)^-- (.*)", r"\\echo @@\1", STEPS))[0]
    for part in out.split("@@")[1:]:
        title, part = part.split("\n", 1)
        print(title + ":")
        print("\n".join("  " + line for line in part.strip("\n").splitlines()))
finally:
    run(BIN / "pg_ctl", "-D", base / "d", "-m", "immediate", "stop")
    shutil.rmtree(base)
