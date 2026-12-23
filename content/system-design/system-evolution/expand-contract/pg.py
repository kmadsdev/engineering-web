"""The six steps on PostgreSQL 17. Makes its own throwaway server.
python3 pg.py steps | errors | trigger | readers | bytes     (the SQL, what programs see, who reads, what lies on the disk)
python3 pg.py bench              (measurement, run it alone)"""
import os, re, shutil, subprocess, sys, tempfile, time
BIN = os.environ.get("PGBIN", "/opt/homebrew/opt/postgresql@17/bin")

def sql(text, *flags, fail=False):
    r = subprocess.run([BIN + "/psql", "-U", "ada", "-h", D, "-Xq", "-v", "VERBOSITY=verbose", *flags, "postgres"], input=text, capture_output=True, text=True)
    if r.stderr and not fail: sys.exit(r.stderr)
    return (r.stdout + re.sub(r"(?m)^LOCATION.*\n|^LINE.*\n|^ +\^\n", "", r.stderr)).strip("\n")

ONE = "CREATE TABLE customers (id bigint PRIMARY KEY, name text NOT NULL);\nINSERT INTO customers VALUES (88213, 'Ana Maria Silva');\n"
ADD = "ALTER TABLE customers ADD COLUMN first_name text, ADD COLUMN last_name text;\n"
SPLIT = "first_name = split_part(name, ' ', 1), last_name = substr(name, length(split_part(name, ' ', 1)) + 2)"

def errors():
    sql(ONE)
    print("1. SELECT * is prepared, then a column is added")
    print(sql("PREPARE q AS SELECT * FROM customers WHERE id = 88213;\nEXECUTE q \\g /dev/null\n" + ADD + "EXECUTE q;", fail=True))
    print("\n2. program D adds a customer, but name is still NOT NULL")
    print(sql("INSERT INTO customers (id, first_name, last_name) VALUES (88214, 'Rui', 'Costa');", fail=True))
    print("\n3. program C is still running when name is dropped")
    print(sql("ALTER TABLE customers DROP COLUMN name;\nUPDATE customers SET name = 'Ana Costa', first_name = 'Ana', last_name = 'Costa' WHERE id = 88213;", fail=True))

    sql("CREATE ROLE letters;\nGRANT SELECT ON customers TO letters;")
    print("\n4. the monthly letters may no longer read the old column, as a test")
    print(sql("DROP TABLE customers;\n" + ONE + ADD + "REVOKE ALL ON customers FROM letters;\nGRANT SELECT (id, first_name, last_name) ON customers TO letters;\nSET ROLE letters;\nSELECT name FROM customers;", fail=True))

def steps():
    sql(ONE + "INSERT INTO customers SELECT i, 'Rui Costa ' || i FROM generate_series(1, 88212) i;\nDELETE FROM customers WHERE id < 85001;")
    print(sql(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "steps.sql")).read()))
    print(sql("SELECT * FROM customers WHERE id > 88211 ORDER BY id;"))

TRIGGER = """CREATE FUNCTION fill_new_form() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
  NEW.first_name := split_part(NEW.name, ' ', 1);
  NEW.last_name  := substr(NEW.name, length(split_part(NEW.name, ' ', 1)) + 2);
  RETURN NEW;
END $$;
CREATE TRIGGER both_forms BEFORE INSERT OR UPDATE OF name ON customers FOR EACH ROW EXECUTE FUNCTION fill_new_form();"""
def trigger():
    sql(ONE + ADD + TRIGGER)
    print(TRIGGER)
    print("\nprogram A knows only name, and the new form follows:")
    print(sql("UPDATE customers SET name = 'Ana Maria Costa' WHERE id = 88213;\nSELECT * FROM customers;", ))
    for title, order in (("a later program sends two fields, and the trigger splits the old text again:", "UPDATE customers SET name = 'Ana Maria Costa', first_name = 'Ana Maria', last_name = 'Costa' WHERE id = 88213;"),
                         ("program D adds a customer without the old column, and the trigger empties the new ones:", "INSERT INTO customers (id, first_name, last_name) VALUES (88214, 'Rui', 'Costa');")):
        print(f"\n{title}\n{order}")
        print(sql("ALTER TABLE customers ALTER COLUMN name DROP NOT NULL;\n" + order + "\nSELECT * FROM customers ORDER BY id DESC LIMIT 1;"))

READERS = "SELECT userid::regrole AS who, calls, query FROM pg_stat_statements\n WHERE query ~* '^select' AND query ~* '\\mname\\M' ORDER BY calls;"
def readers():
    sql("CREATE EXTENSION pg_stat_statements;\n" + ONE + ADD + "CREATE ROLE letters LOGIN;\nGRANT SELECT ON customers TO letters;\nCREATE ROLE web LOGIN;\nGRANT ALL ON customers TO web;\nSELECT pg_stat_statements_reset() \\g /dev/null\n")
    sql("SET ROLE web;\n" + "SELECT first_name, last_name FROM customers WHERE id = 88213 \\g /dev/null\n" * 1200 + "UPDATE customers SET name = 'Ana Maria Silva', first_name = 'Ana', last_name = 'Maria Silva' WHERE id = 88213;\nRESET ROLE;\nSET ROLE letters;\nSELECT id, name FROM customers \\g /dev/null\n")
    print(READERS + "\n")
    print(sql(READERS))
    print("\nmay letters still read name?")
    print(sql("""REVOKE ALL ON customers FROM letters;
GRANT SELECT (id, first_name, last_name) ON customers TO letters;
SELECT has_column_privilege('letters', 'customers', 'name', 'SELECT') AS still;"""))

def show(title):
    print("\n" + title)
    for line in sql("SELECT lp, t_infomask2 & 2047, t_hoff, t_bits, encode(t_data, 'hex') FROM heap_page_items(get_raw_page('customers', 0)) WHERE t_data IS NOT NULL;", "-At").splitlines():
        lp, atts, hoff, bits, data = line.split("|")
        text = "".join(chr(b) if 32 <= b < 127 else "." for b in bytes.fromhex(data))
        print(f"row version {lp}: {atts} columns, null bits {bits or '-'}, {len(data) // 2} bytes\n  {data}\n  {text}")

def rows():
    sql("CREATE EXTENSION pageinspect;\n" + ONE)
    show("before")
    sql(ADD)
    show("after ADD COLUMN: the same bytes")
    sql("UPDATE customers SET " + SPLIT + ";\nVACUUM customers;")
    show("filled")
    sql("ALTER TABLE customers DROP COLUMN name;")
    show("after DROP COLUMN: the old name is still there")
    print(sql("SELECT attnum, attname, attisdropped FROM pg_attribute WHERE attrelid = 'customers'::regclass AND attnum > 0 ORDER BY 1;"))
    sql("UPDATE customers SET last_name = 'Maria Costa';\nVACUUM customers;")
    show("the next change of this row")

N = 1_000_000
def bench():
    make = f"DROP TABLE IF EXISTS customers;\nCREATE TABLE customers (id bigint PRIMARY KEY, name text NOT NULL, mail text, street text, city text);\nINSERT INTO customers SELECT i, 'Ana Maria Silva-' || i, 'ana' || i || '@example.com', 'Rua das Flores ' || i % 900, 'city ' || i % 500 FROM generate_series(1, {N}) i;\nVACUUM ANALYZE customers;\nCHECKPOINT;\n"
    size = lambda: int(sql("SELECT pg_table_size('customers');", "-At")) / 1e6
    def timed(name, statement):
        ms = float(re.findall(r"Time: ([\d.]+) ms", sql("SET statement_timeout = 0;\n\\timing on\n" + statement))[-1])
        print(f"{name:52}{ms:10,.1f} ms")
        return ms
    sql(make)
    print(f"{N:,} rows, {size():.0f} MB")
    timed("ADD COLUMN, may be empty", "ALTER TABLE customers ADD COLUMN first_name text, ADD COLUMN last_name text;")
    timed("ADD COLUMN with DEFAULT 'none'", "ALTER TABLE customers ADD COLUMN x text NOT NULL DEFAULT 'none';")
    timed("ADD COLUMN with DEFAULT gen_random_uuid()", "ALTER TABLE customers ADD COLUMN y uuid DEFAULT gen_random_uuid();")
    sql(make + ADD)
    times, start = [], time.time()
    for low in range(1, N, 5000):
        times.append(f"UPDATE customers SET {SPLIT} WHERE id >= {low} AND id < {low + 5000} AND first_name IS NULL;" + ("\nVACUUM customers;" if low % 100_000 == 95_001 else ""))
    out = [float(x) for x in re.findall(r"Time: ([\d.]+) ms", sql("\\timing on\n" + "\n".join(t for t in times)))]
    ups = sorted(out)[:len(times)]
    print(f"{'filling 5,000 rows, median of ' + str(len(times)) + ' groups':52}{ups[len(ups) // 2]:10,.1f} ms\n{'  the table afterwards':52}{size():10,.0f} MB")
    timed("SET NOT NULL, reads every row under the strong lock", "ALTER TABLE customers ALTER last_name SET NOT NULL;")
    timed("ADD CHECK (... IS NOT NULL) NOT VALID", "ALTER TABLE customers ADD CONSTRAINT f CHECK (first_name IS NOT NULL) NOT VALID;")
    timed("VALIDATE CONSTRAINT, reads every row, others work on", "ALTER TABLE customers VALIDATE CONSTRAINT f;")
    timed("SET NOT NULL with that check in place", "ALTER TABLE customers ALTER first_name SET NOT NULL;")
    timed("DROP COLUMN", "ALTER TABLE customers DROP COLUMN name;")
    print(f"{'  the table afterwards':52}{size():10,.0f} MB")
    sql(make + ADD)
    timed("filling all rows in one UPDATE", f"UPDATE customers SET {SPLIT};")
    print(f"{'  the table afterwards':52}{size():10,.0f} MB")

D = tempfile.mkdtemp(prefix="pg-", dir="/tmp")                  # a short path: a socket's name has at most 103 characters
try:
    subprocess.run([BIN + "/initdb", "-U", "ada", "-A", "trust", "--locale=C", "-E", "UTF8", "-D", D + "/data"], check=True, capture_output=True)
    subprocess.run([BIN + "/pg_ctl", "-w", "-D", D + "/data", "-l", D + "/server.log", "-o", f"-c listen_addresses='' -c shared_buffers=1GB -c max_wal_size=8GB -c autovacuum=off -c shared_preload_libraries=pg_stat_statements -c client_min_messages=warning -k {D}", "start"], check=True, capture_output=True)
    {"steps": steps, "errors": errors, "trigger": trigger, "readers": readers, "bytes": rows, "bench": bench}[sys.argv[1]]()
finally:
    subprocess.run([BIN + "/pg_ctl", "-D", D + "/data", "-m", "immediate", "stop"], capture_output=True)
    shutil.rmtree(D, ignore_errors=True)
