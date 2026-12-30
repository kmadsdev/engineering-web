"""The books of one teapot in PostgreSQL 17. Run: python3 books.py story | errors | bytes | held | night | size"""
import sys
import pg

CLEARING, FEES, BANK, TRANSIT, RENT, SHOP, OTHER = 1, 2, 3, 4, 5, 1000, 1001
NAMES = {CLEARING: "card clearing", FEES: "fee revenue", BANK: "bank", TRANSIT: "in transit", RENT: "office rent", SHOP: "owed to shop", OTHER: "owed to shop 2"}
STORY = [  # key, date, entries in cents (positive = debit), number of the transaction that it reverses
    ("pay_3K8D2WQ7/capture", "2026-03-14", {CLEARING: 12990, SHOP: -12583, FEES: -407}, None),
    ("pay_3K8D2WQ7/refund/1", "2026-03-20", {SHOP: 5600, CLEARING: -5600}, None),
    ("pay_3K8D2WQ7/refund/1/reversal", "2026-03-20", {SHOP: -5600, CLEARING: 5600}, 2),
    ("pay_3K8D2WQ7/refund/1/corrected", "2026-03-20", {SHOP: 6500, CLEARING: -6500}, None),
    ("statement/2026-03-23/1", "2026-03-23", {BANK: 6490, CLEARING: -6490}, None),
    ("payout/817", "2026-03-31", {SHOP: 6083, BANK: -6083}, None),
    ("pay_3K8D2WQ7/dispute/1", "2026-05-11", {SHOP: 1500, BANK: -1500}, None),
    ("pay_3K8D2WQ7/dispute/1/won", "2026-06-22", {BANK: 1500, SHOP: -1500}, None)]


def post(key, date, entries, reverses=None):
    rows = ", ".join(f"({n}, {account}, {amount})" for n, (account, amount) in enumerate(entries.items(), 1))
    return f"""WITH t AS (INSERT INTO txn (business_key, effective_date, reverses)
                 VALUES ('{key}', '{date}', {reverses or 'NULL'}) RETURNING id),
               e(line, account, amount) AS (VALUES {rows}),
               b AS (UPDATE account SET balance = balance + e.amount FROM e WHERE id = e.account)
          INSERT INTO entry SELECT t.id, e.line, e.account, 'EUR', e.amount FROM t, e;"""


def euros(cents):
    return "0" if int(cents) == 0 else f"{int(cents) / 100:.2f}"


def begin():
    pg.start("fsync=off")
    pg.sql("INSERT INTO account VALUES " + ", ".join(f"({i}, '{name}', 'EUR')" for i, name in NAMES.items()))


def story():
    print(f"{'#':>2} {'date':<11}{'event':<33}{'clearing':>9}{'bank':>8}{'fees':>7}{'shop':>9}{'sum':>5}")
    for n, step in enumerate(STORY, 1):
        pg.sql(post(*step))
        after = dict(pg.sql("SELECT account_id, sum(amount) FROM entry GROUP BY 1"))
        total = sum(int(v) for v in after.values())
        cells = [euros(after.get(str(i), 0)) for i in (CLEARING, BANK, FEES, SHOP)]
        print(f"{n:>2} {step[1]:<11}{step[0].replace('pay_3K8D2WQ7/', ''):<33}{cells[0]:>9}{cells[1]:>8}{cells[2]:>7}{cells[3]:>9}{euros(total):>5}")


def errors():
    pg.sql(post(*STORY[0]) + post(*STORY[1]) + post(*STORY[2]))
    pg.sql("CREATE ROLE app; GRANT SELECT, INSERT ON txn, entry TO app; GRANT SELECT, UPDATE (balance) ON account TO app;")
    tries = [("a fee of 4.06 in place of 4.07", post("pay_X/capture", "2026-03-14", {CLEARING: 12990, SHOP: -12583, FEES: -406})),
             ("the same capture again", post(*STORY[0])),
             ("the same mistake reversed again", post("second/reversal", "2026-03-21", {SHOP: -5600, CLEARING: 5600}, 2)),
             ("a USD entry on a EUR account", post("pay_Y/capture", "2026-03-14", {CLEARING: 100, FEES: -100}).replace("'EUR'", "'USD'")),
             ("two more entries on an old line", "INSERT INTO entry VALUES (1, 4, 1, 'EUR', 100), (1, 5, 1000, 'EUR', -100);"),
             ("the application edits a row", "SET ROLE app; UPDATE entry SET amount = 6500 WHERE txn_id = 2 AND line = 1;")]
    for what, statement in tries:
        print(f"{what}\n    {pg.sql(statement, may_fail=True)}")
    rows, total = pg.sql("SELECT count(*), sum(amount) FROM entry")[0]
    print(f"entries afterwards: {rows}, sum {total}")
    assert rows == "7" and total == "0"


def show_bytes():
    pg.sql("CREATE EXTENSION pageinspect;" + post(*STORY[0]))
    print("line  length  header  txn_id            line  padding       account_id        currency  padding   amount")
    for line, length, header, h in pg.sql("""SELECT lp, lp_len, t_hoff, encode(t_data, 'hex')
                                             FROM heap_page_items(get_raw_page('entry', 0))"""):
        parts = [h[a * 2:b * 2] for a, b in ((0, 8), (8, 10), (10, 16), (16, 24), (24, 28), (28, 32), (32, 40))]
        print(f"{line:>4}  {length:>6}  {header:>6}  " + "  ".join(parts))
        assert int.from_bytes(bytes.fromhex(parts[-1]), "little", signed=True) in (12990, -12583, -407)
    pg.sql("""CREATE TABLE packed (txn_id bigint, account_id bigint, amount bigint, line smallint, currency char(3));
              CREATE TABLE plain (LIKE entry);
              INSERT INTO plain SELECT n, 1, 1000, 'EUR', 12990 FROM generate_series(1, 300000) n;
              INSERT INTO packed SELECT n, 1000, 12990, 1, 'EUR' FROM generate_series(1, 300000) n;""")
    for table in ("plain", "packed"):
        size = int(pg.sql(f"SELECT pg_relation_size('{table}')")[0][0])
        print(f"300,000 rows, columns {'as in schema.sql' if table == 'plain' else 'sorted by size  '}: {size / 300000:.1f} bytes per row")


PAYOUT = """WITH shop AS (UPDATE account SET balance = balance + :a
              WHERE id = 1000 AND balance + held + :a <= 0 RETURNING id),
     transit AS (UPDATE account SET balance = account.balance - :a FROM shop WHERE account.id = 4),
     t AS (INSERT INTO txn (business_key, effective_date)
           SELECT ':key', '2026-03-31' FROM shop RETURNING id)
INSERT INTO entry SELECT t.id, l, CASE l WHEN 1 THEN 1000 ELSE 4 END, 'EUR',
                         CASE l WHEN 1 THEN :a ELSE -:a END FROM t, generate_series(1, 2) l RETURNING txn_id;"""


def held():
    pg.sql("ALTER TABLE account ADD held bigint NOT NULL DEFAULT 0;" + post("opening", "2026-03-14", {BANK: 42000, CLEARING: 8000, SHOP: -50000}))
    pg.sql("UPDATE account SET held = 8000 + 4000 WHERE id = 1000;")
    free = lambda: int(pg.sql("SELECT -(balance + held) FROM account WHERE id = 1000")[0][0]) / 100

    def pay(key, cents):
        before = free()
        if pg.sql(PAYOUT.replace(":a", str(cents)).replace(":key", key)):
            answer = "paid"
        else:                                               # no row: a repeat, or really not enough?
            answer = "paid before" if pg.sql(f"SELECT id FROM txn WHERE business_key = '{key}'") else "refused"
        print(f"{key}  {before:>7.2f} available, {cents / 100:>6.2f} wanted: {answer}")
    pay("payout/818", 38001), pay("payout/819", 38000), pay("payout/819", 38000), pay("payout/820", 8000)
    pg.sql("BEGIN;" + post("statement/2026-04-01/1", "2026-04-01", {BANK: 8000, CLEARING: -8000}) + "UPDATE account SET held = held - 8000 WHERE id = 1000; COMMIT;")
    print("the bank sends the 80.00, held goes down by 80.00")
    pay("payout/820", 8000)
    assert free() == 0 and all(not pg.sql(CHECKS[c]) for c in ("zero", "each", "copy", "sign"))


CHECKS = {"zero": "SELECT 1 FROM entry GROUP BY currency HAVING sum(amount) <> 0",
          "each": "SELECT 1 FROM entry GROUP BY txn_id, currency HAVING sum(amount) <> 0",
          "copy": "SELECT 1 FROM account a LEFT JOIN entry e ON e.account_id = a.id GROUP BY a.id HAVING a.balance <> coalesce(sum(e.amount), 0)",
          "sign": "SELECT 1 FROM entry WHERE account_id >= 1000 GROUP BY account_id HAVING sum(amount) > 0",
          "cover": "SELECT 1 FROM (SELECT account_id, sum(amount) AS s FROM entry GROUP BY 1) b HAVING coalesce(sum(s) FILTER (WHERE account_id IN (1, 3, 4)), 0) < -coalesce(sum(s) FILTER (WHERE account_id >= 1000 AND s < 0), 0)",
          "bank": "SELECT 1 FROM closing WHERE amount <> (SELECT sum(amount) FROM entry WHERE account_id = 3)",
          "network": "SELECT 1 FROM outside o LEFT JOIN (SELECT business_key AS k, amount FROM txn JOIN entry ON txn_id = id AND account_id = 1) b ON b.k = o.key WHERE b.amount IS DISTINCT FROM o.amount",
          "order": "SELECT 1 FROM outside o JOIN txn t ON business_key = o.key WHERE NOT EXISTS (SELECT 1 FROM entry WHERE txn_id = t.id AND account_id = o.shop)"}
MISTAKES = {"none": "",
            "fee entry deleted by hand": "DELETE FROM entry WHERE txn_id = 1 AND account_id = 2; UPDATE account SET balance = balance + 407 WHERE id = 2;",
            "stored balance edited by hand": "UPDATE account SET balance = balance - 5000 WHERE id = 1000;",
            "refund of 56.00 in place of 65.00": "UPDATE entry SET amount = sign(amount) * 5600 WHERE txn_id = 2; UPDATE account SET balance = balance + 900 WHERE id = 1; UPDATE account SET balance = balance - 900 WHERE id = 1000;",
            "refund booked on another shop": "UPDATE entry SET account_id = 1001 WHERE txn_id = 2 AND account_id = 1000; UPDATE account SET balance = balance - 6500 WHERE id = 1000; UPDATE account SET balance = balance + 6500 WHERE id = 1001;",
            "refund never booked": "DELETE FROM entry WHERE txn_id = 2; DELETE FROM txn WHERE id = 2; UPDATE account SET balance = balance + 6500 WHERE id = 1; UPDATE account SET balance = balance - 6500 WHERE id = 1000;",
            "payout of 100.00, only 60.83 owed": post("payout/818", "2026-03-31", {SHOP: 10000, BANK: -10000}) + "UPDATE closing SET amount = amount - 10000;",
            "office rent from the shops' money": post("rent/3", "2026-03-31", {RENT: 10000, BANK: -10000}) + "UPDATE closing SET amount = amount - 10000;",
            "bank charge of 5.00 not booked": "UPDATE closing SET amount = amount - 500;"}


def night():
    pg.sql(post(*STORY[0]) + post("pay_3K8D2WQ7/refund/1", "2026-03-20", {SHOP: 6500, CLEARING: -6500}) +
           post("pay_9/capture", "2026-03-14", {CLEARING: 20000, OTHER: -19390, FEES: -610}) +
           post("statement/2026-03-23/1", "2026-03-23", {BANK: 26490, CLEARING: -26490}))
    pg.sql("""CREATE TABLE closing (amount bigint); INSERT INTO closing VALUES (26490);   -- the last line of the bank's statement
              CREATE TABLE outside (key text, amount bigint, shop bigint);
              INSERT INTO outside VALUES ('pay_3K8D2WQ7/capture', 12990, 1000), ('pay_3K8D2WQ7/refund/1', -6500, 1000), ('pay_9/capture', 20000, 1001);""")
    print(f"{'mistake':<36}" + "".join(f"{c:>8}" for c in CHECKS))
    for name, change in MISTAKES.items():
        script = "BEGIN;" + change + "".join(f"SELECT count(*) FROM ({q}) x;" for q in CHECKS.values()) + "ROLLBACK;"
        found = [row[0] != "0" for row in pg.sql(script)]
        print(f"{name:<36}" + "".join(f"{'FOUND' if f else '-':>8}" for f in found))


def size():
    pg.sql("""ALTER TABLE entry DISABLE TRIGGER ALL;
              INSERT INTO txn (business_key, effective_date) SELECT 'pay_' || upper(substr(md5(n::text), 1, 3) || lpad(to_hex(n), 5, '0')) || '/capture', '2026-03-14' FROM generate_series(1, 200000) n;
              INSERT INTO entry SELECT id, l, CASE l WHEN 1 THEN 1 WHEN 2 THEN 1000 + id * 7919 % 100000 ELSE 2 END, 'EUR',
                     CASE l WHEN 1 THEN 12990 WHEN 2 THEN -12583 ELSE -407 END FROM txn, generate_series(1, 3) l ORDER BY id, l;""")
    total = 0
    for table, rows in (("entry", 3), ("txn", 1)):
        heap, *indexes = [int(r[0]) / 200000 for r in pg.sql(f"SELECT pg_relation_size('{table}') UNION ALL (SELECT pg_relation_size(indexrelid) FROM pg_index WHERE indrelid = '{table}'::regclass ORDER BY indexrelid)")]
        total += heap + sum(indexes)
        print(f"{rows} row{'s' if rows > 1 else ' '} in {table:<6}{heap:6.1f} bytes   indexes " + " + ".join(f"{i:.1f}" for i in indexes) + f" = {sum(indexes):.1f}")
    print(f"together     {total:7.1f} bytes   x 2,000,000 x 365 = {total * 2e6 * 365 / 1e9:.0f} GB a year")


begin()
{"story": story, "errors": errors, "bytes": show_bytes, "held": held, "night": night, "size": size}[sys.argv[1]]()
