"""50 withdrawals of 10.00 at once from a shop that is owed 125.83. Run: python3 overdraft.py"""
import re
import pg

BOOK = """WITH t AS (INSERT INTO txn (business_key, effective_date) VALUES (gen_random_uuid(), '2026-03-31') RETURNING id)
INSERT INTO entry SELECT t.id, l, CASE l WHEN 1 THEN 1000 ELSE 4 END, 'EUR', CASE l WHEN 1 THEN 1000 ELSE -1000 END FROM t, generate_series(1, 2) l;
"""
SUM = "SELECT -sum(amount) AS owed FROM entry WHERE account_id = 1000 \\gset\n"
IF = "\\sleep 5 ms\n\\if :owed >= 1000\n" + BOOK + "\\endif\nCOMMIT;\n"
CONDITIONAL = """
WITH shop AS (UPDATE account SET balance = balance + 1000
              WHERE id = 1000 AND balance + 1000 <= 0 RETURNING id),
     transit AS (UPDATE account SET balance = account.balance - 1000 FROM shop WHERE account.id = 4),
     t AS (INSERT INTO txn (business_key, effective_date)
           SELECT gen_random_uuid(), '2026-03-31' FROM shop RETURNING id)
INSERT INTO entry SELECT t.id, l, CASE l WHEN 1 THEN 1000 ELSE 4 END, 'EUR',
                         CASE l WHEN 1 THEN 1000 ELSE -1000 END FROM t, generate_series(1, 2) l;
"""
LOCK = "BEGIN;\nSELECT 1 AS x FROM account WHERE id = 1000 FOR UPDATE \\gset\n"
DESIGNS = [("read, then insert, READ COMMITTED", "BEGIN;\n" + SUM + IF, 1),
           ("the same, REPEATABLE READ", "BEGIN ISOLATION LEVEL REPEATABLE READ;\n" + SUM + IF, 1),
           ("the same, SERIALIZABLE, no retry", "BEGIN ISOLATION LEVEL SERIALIZABLE;\n" + SUM + IF, 1),
           ("the same, SERIALIZABLE, with retry", "BEGIN ISOLATION LEVEL SERIALIZABLE;\n" + SUM + IF, 10000),
           ("lock the account row first", LOCK + SUM + IF, 1),
           ("the same lock, REPEATABLE READ", LOCK.replace("BEGIN;", "BEGIN ISOLATION LEVEL REPEATABLE READ;") + SUM + IF, 1),
           ("the first again, trigger and CHECK", "BEGIN;\n" + SUM + IF, 1),
           ("one conditional UPDATE", CONDITIONAL, 1)]
KEEP = """CREATE FUNCTION keep_balance() RETURNS trigger LANGUAGE plpgsql AS $$ BEGIN
  UPDATE account a SET balance = balance + n.change
    FROM (SELECT account_id, sum(amount) AS change FROM new_rows GROUP BY account_id) n WHERE a.id = n.account_id;
  RETURN NULL;
END $$;
CREATE TRIGGER keep AFTER INSERT ON entry REFERENCING NEW TABLE AS new_rows FOR EACH STATEMENT EXECUTE FUNCTION keep_balance();
ALTER TABLE entry DISABLE TRIGGER keep;"""

pg.start("wal_sync_method=fsync_writethrough")
pg.sql(KEEP)
print(f"{'design':<37}{'paid out':>9}{'still owed':>12}{'retries':>9}{'all sums':>10}")
for name, script, tries in DESIGNS:
    pg.sql("""BEGIN; TRUNCATE entry, txn, account RESTART IDENTITY CASCADE;
              INSERT INTO account VALUES (1, 'card clearing', 'EUR', 12583), (4, 'in transit', 'EUR', 0), (1000, 'owed to shop', 'EUR', -12583);
              INSERT INTO txn (business_key, effective_date) VALUES ('opening', '2026-03-14');
              INSERT INTO entry VALUES (1, 1, 1, 'EUR', 12583), (1, 2, 1000, 'EUR', -12583); COMMIT;""")
    trigger = "trigger" in name                             # only here the database itself changes the balance
    if trigger:
        pg.sql("ALTER TABLE entry ENABLE TRIGGER keep; UPDATE account SET max_balance = 0 WHERE id = 1000;")
    out = pg.pgbench(script, "-c", "50", "-j", "8", "-t", "1", f"--max-tries={tries}")
    retries = re.search(r"total number of retries: (\d+)", out)
    n, owed, total = pg.sql("""SELECT (SELECT count(*) - 1 FROM txn), (SELECT -sum(amount) FROM entry WHERE account_id = 1000),
                                      (SELECT sum(amount) FROM entry)""")[0]
    if trigger:
        pg.sql("ALTER TABLE entry DISABLE TRIGGER keep;")
        assert n == "12"
    print(f"{name:<37}{n:>9}{int(owed) / 100:>12.2f}{retries[1] if retries else 0:>9}{total:>10}")
wrong = pg.sql("SELECT a.id FROM account a JOIN entry e ON e.account_id = a.id GROUP BY a.id HAVING a.balance <> sum(e.amount)")
assert not wrong and n == "12"                              # after the last design every stored balance is the sum of its entries
