# Enums in a real PostgreSQL 17: python3 pg.py add, order, bytes. Makes its own throwaway server and removes it.
import os, subprocess, sys, tempfile
BIN = next((p for p in ("/opt/homebrew/opt/postgresql@17/bin", "/usr/lib/postgresql/17/bin") if os.path.isdir(p)), None)
SETUP = """
CREATE EXTENSION pageinspect;
CREATE TYPE payment_status AS ENUM ('created', 'paid', 'failed', 'refunded', 'expired');
CREATE TABLE payment (id int PRIMARY KEY, status payment_status NOT NULL);
INSERT INTO payment VALUES (7001, 'paid'), (7002, 'refunded');
"""
SHOW = {
"add": """
BEGIN;
ALTER TYPE payment_status ADD VALUE 'charged_back';
UPDATE payment SET status = 'charged_back' WHERE id = 7001;
ROLLBACK;
ALTER TYPE payment_status ADD VALUE 'charged_back';
UPDATE payment SET status = 'charged_back' WHERE id = 7001;
UPDATE payment SET status = 'chargedback' WHERE id = 7001;
ALTER TYPE payment_status DROP VALUE 'expired';
""",
"order": """
ALTER TYPE payment_status ADD VALUE 'charged_back' AFTER 'refunded';
SELECT enumlabel, enumsortorder, oid, oid::int % 2 AS odd FROM pg_enum ORDER BY enumsortorder;
""",
"bytes": """
ALTER TYPE payment_status ADD VALUE 'charged_back';
UPDATE payment SET status = 'charged_back' WHERE id = 7001;
SELECT oid, to_hex(oid::int) AS hex, enumlabel FROM pg_enum WHERE enumlabel IN ('paid', 'charged_back') ORDER BY enumsortorder;
SELECT lp AS place, t_data AS bytes_of_the_row FROM heap_page_items(get_raw_page('payment', 0)) ORDER BY lp;
ALTER TYPE payment_status RENAME VALUE 'charged_back' TO 'disputed';
SELECT status, pg_column_size(status) AS bytes, t_data AS bytes_of_the_row FROM payment, heap_page_items(get_raw_page('payment', 0)) WHERE id = 7001 AND lp = 3;
"""}
what = sys.argv[1] if len(sys.argv) > 1 else ""
if what not in SHOW: sys.exit("say what to show: add, order or bytes")
if not BIN: sys.exit("needs PostgreSQL 17")
def run(*a, **k): return subprocess.run([f"{BIN}/{a[0]}", *a[1:]], capture_output=True, text=True, timeout=60, **k)
with tempfile.TemporaryDirectory(dir="/tmp") as d:
    run("initdb", "-D", d + "/data", "-A", "trust", "-U", "beach", "--locale=C", "-E", "UTF8").check_returncode()
    subprocess.run([f"{BIN}/pg_ctl", "-D", d + "/data", "-o", f"-c listen_addresses='' -k {d} -c fsync=off", "-w", "start"], check=True, stdout=subprocess.DEVNULL, timeout=60)
    try:
        psql = ("psql", "-X", "-h", d, "-U", "beach", "postgres", "-P", "footer=off", "-v", "VERBOSITY=terse")
        run(*psql, "-q", "-v", "ON_ERROR_STOP=1", input=SETUP).check_returncode()
        # -a prints each command before its answer. Errors go to the same place as answers.
        out = subprocess.run([f"{BIN}/{psql[0]}", *psql[1:], "-a", "-q"], input=SHOW[what].lstrip(), stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=60).stdout
        print("\n".join(l.rstrip() for l in out.splitlines() if l.strip()))
    finally: subprocess.run([f"{BIN}/pg_ctl", "-D", d + "/data", "-m", "immediate", "stop"], stdout=subprocess.DEVNULL)
