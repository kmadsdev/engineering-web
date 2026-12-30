"""Moves 50 shops from a balance column to the ledger while 8 clients keep writing. Run: python3 migrate.py (about 15 s)"""
import re, subprocess, tempfile
import pg

SETUP = """TRUNCATE entry, txn, account RESTART IDENTITY CASCADE; DROP TABLE IF EXISTS shop, asked;
CREATE TABLE shop (id bigint PRIMARY KEY, owed bigint NOT NULL, in_ledger boolean NOT NULL DEFAULT false);
CREATE TABLE asked (shop bigint, amount bigint);           -- what the clients wanted: the truth for the comparison
INSERT INTO shop SELECT i, 20000 FROM generate_series(1000, 1049) i;
INSERT INTO account SELECT id, 'owed to shop ' || id, 'EUR' FROM shop;
INSERT INTO account VALUES (4, 'in transit', 'EUR'), (9, 'opening balances', 'EUR');
CREATE OR REPLACE FUNCTION book(s bigint, other bigint, a bigint) RETURNS void LANGUAGE sql AS $$
  WITH t AS (INSERT INTO txn (business_key, effective_date) VALUES (gen_random_uuid(), '2026-03-14') RETURNING id)
  INSERT INTO entry SELECT id, 1, s, 'EUR', -a FROM t UNION ALL SELECT id, 2, other, 'EUR', a FROM t;
  UPDATE account SET balance = balance - a WHERE id = s;
  UPDATE account SET balance = balance + a WHERE id = other;
$$;
CREATE OR REPLACE FUNCTION write_both(s bigint, a bigint) RETURNS void LANGUAGE plpgsql AS $$
DECLARE switched_on boolean; BEGIN
  SELECT in_ledger INTO switched_on FROM shop WHERE id = s FOR UPDATE;   -- first the lock, with it the switch
  UPDATE shop SET owed = owed + a WHERE id = s;
  IF switched_on THEN PERFORM book(s, 4, a); END IF;
END $$;"""
OPEN = """BEGIN; SELECT owed AS old FROM shop WHERE id = {id} {lock} \\gset
SELECT pg_sleep(0.005); SELECT book({id}, 9, :old); UPDATE shop SET in_ledger = true WHERE id = {id}; COMMIT;"""
CLIENT = "\\set s random(1000, 1049)\n\\set a random(-500, 500) * 2 + 1\nBEGIN;\n{call}\nINSERT INTO asked VALUES (:s, :a);\nCOMMIT;\n"
OLD, BOTH, LEDGER = (CLIENT.replace("{call}", call) for call in (
    "UPDATE shop SET owed = owed + :a WHERE id = :s;", "SELECT write_both(:s, :a);", "SELECT book(:s, 4, :a);"))
# one statement, so both sides are seen at the same moment
DIFFERENT = """SELECT count(*) FROM shop s JOIN (SELECT account_id, -sum(amount) AS owed FROM entry GROUP BY 1) e ON e.account_id = s.id
               WHERE s.in_ledger AND s.owed <> e.owed"""
WRONG = """SELECT count(*) FROM account a LEFT JOIN (SELECT shop, sum(amount) AS a FROM asked GROUP BY 1) w ON w.shop = a.id
           LEFT JOIN (SELECT account_id, sum(amount) AS s FROM entry GROUP BY 1) e ON e.account_id = a.id
           WHERE a.balance <> coalesce(e.s, 0) OR (a.id >= 1000 AND -a.balance <> 20000 + coalesce(w.a, 0))"""


def clients(script, seconds, count=4):
    """Starts clients that write without a pause, and gives back the running program."""
    path = tempfile.mktemp(dir=pg.FOLDER)
    open(path, "w").write(script)
    return subprocess.Popen([pg.BIN + "pgbench", "-h", pg.FOLDER, "-U", "ada", "-n", "-f", path, "-c", str(count), "-T", str(seconds), "postgres"],
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)


def ended(*running):
    for program in running:
        out, errors = program.communicate(timeout=30)
        assert program.returncode == 0 and int(re.search(r"processed: (\d+)", out)[1]) > 100, errors


def open_all(lock="FOR UPDATE"):
    for shop in range(1000, 1050):
        pg.sql(OPEN.format(id=shop, lock=lock))


def show(step, query):
    n = int(pg.sql(query)[0][0])
    print(f"{step:<58}{'none' if n == 0 else 'FOUND':>8}")
    return n


pg.start()
print(f"{'while clients write':<58}{'wrong':>8}")
pg.sql(SETUP)
ended(clients(OLD, 1), clients(BOTH, 1))                    # step 1: both programs side by side, all switches off
assert pg.sql("SELECT count(*) FROM entry")[0] == ["0"]
running = clients(BOTH, 4, 8)                               # step 2: only the new program is left
open_all()
assert show("all 50 shops opened, compared while writes go on", DIFFERENT) == 0
ended(running)
assert show("compared again after the last write", DIFFERENT) == 0
assert show("ledger against what the clients asked for", WRONG) == 0
ended(clients(BOTH, 1), clients(LEDGER, 1))                 # the next program writes only the ledger, nobody reads the column now
assert show("old column, once a program writes only the ledger", DIFFERENT) > 0
running = clients(LEDGER, 2, 8)
pg.sql("DROP TABLE shop;")
ended(running)
assert show("ledger after the old column is dropped", WRONG) == 0
for name, script, lock in (("mistake: the old program still runs at step 2", OLD, "FOR UPDATE"), ("mistake: a shop is opened without the lock", BOTH, "")):
    pg.sql(SETUP)
    running = clients(script, 3, 8)
    open_all(lock)
    ended(running)
    assert show(name, DIFFERENT) > 0
assert pg.sql("SELECT sum(amount) FROM entry")[0] == ["0"]
