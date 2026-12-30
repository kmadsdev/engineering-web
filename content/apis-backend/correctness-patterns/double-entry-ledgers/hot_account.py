"""32 clients book payments that all credit the fee account, in ten designs. Run: python3 hot_account.py (about 80 s)"""
import re, statistics
import pg

NET = "\\sleep 500 us\n"                                    # one network round trip to the database
HEAD = "\\set shop random(1000, 1999)\n\\set slot 100 + random(0, {last})\n"
TXN = "INSERT INTO txn (business_key, effective_date) VALUES (gen_random_uuid(), '2026-03-14') RETURNING id AS t \\gset\n"
ROWS = "INSERT INTO entry VALUES (:t, 1, 1, 'EUR', 12990), (:t, 2, :shop, 'EUR', -12583), (:t, 3, {fee}, 'EUR', -407);\n"
SHOP = "UPDATE account SET balance = balance - 12583 WHERE id = :shop;\n"
FEE = "UPDATE account SET balance = balance - 407 WHERE id = {fee};\n"
BATCH = """WITH p AS (SELECT gen_random_uuid()::text k, 1000 + n * 10 + :slot % 10 s FROM generate_series(0, 99) n),
  t AS (INSERT INTO txn (business_key, effective_date) SELECT k, '2026-03-14' FROM p RETURNING id, business_key),
  u AS (UPDATE account SET balance = balance - 12583 FROM p WHERE id = p.s),
  f AS (UPDATE account SET balance = balance - 40700 WHERE id = 2)
  INSERT INTO entry SELECT t.id, l, CASE l WHEN 1 THEN 1 WHEN 2 THEN p.s ELSE 2 END, 'EUR',
    CASE l WHEN 1 THEN 12990 WHEN 2 THEN -12583 ELSE -407 END FROM t JOIN p ON k = business_key, generate_series(1, 3) l;
"""


def script(statements, fee="2", last=15):
    text = HEAD + "BEGIN;\n" + NET + "".join(s + NET for s in statements) + "COMMIT;\n"
    return text.replace("{fee}", fee).replace("{last}", str(last))


designs = [("fee row locked first", script(["SELECT balance FROM account WHERE id = 2 FOR UPDATE;\n", TXN, ROWS, SHOP, FEE]), 32, 1),
           ("fee row locked last", script([TXN, ROWS, SHOP, FEE]), 32, 1)]
designs += [(f"{n} fee rows, one at random", script([TXN, ROWS, SHOP, FEE], ":slot", n - 1), 32, 1) for n in (2, 4, 8, 16, 32, 64)]
designs += [("a new row per payment", script([TXN, ROWS, SHOP, "INSERT INTO balance_delta VALUES (2, -407);\n"]), 32, 1),
            ("batch of 100, one client", script([BATCH]), 1, 100)]

FRESH = """TRUNCATE entry, txn, account, balance_delta RESTART IDENTITY CASCADE;
           INSERT INTO account SELECT i, 'a' || i, 'EUR' FROM generate_series(1, 1999) i; CHECKPOINT;"""
PROOF = """SELECT (SELECT sum(amount) FROM entry), (SELECT sum(amount) FROM entry WHERE account_id BETWEEN 2 AND 999)
           - (SELECT sum(balance) FROM account WHERE id BETWEEN 2 AND 999) - (SELECT coalesce(sum(amount), 0) FROM balance_delta)"""


def measure(text, clients, size, seconds="2"):
    """Payments per second, and how long a commit and a pause really take, in ms."""
    pg.sql(FRESH)
    out = pg.pgbench(text, "-c", str(clients), "-j", "8", "-T", seconds, "-r")
    took = lambda what: statistics.mean(float(ms) for ms in re.findall(rf"([\d.]+) +\d+ +{what}", out))
    assert pg.sql(PROOF)[0] == ["0", "0"]                   # every line adds up, and every fee is in a balance or a delta
    return float(re.search(r"tps = ([\d.]+)", out)[1]) * size, took("COMMIT"), took(r"\\sleep")


pg.start("wal_sync_method=fsync_writethrough", "max_wal_size=4GB")
measure(designs[1][1], 32, 1)                               # warms up, doesn't count
runs = {name: [] for name, *_ in designs}
for _ in range(3):                                          # the designs take turns, and the middle one of three counts
    for name, *design in designs:
        runs[name].append(measure(*design))
print(f"{'design':<30}{'payments/s':>11}{'commit, ms':>12}")
middle = {name: [statistics.median(column) for column in zip(*three)] for name, three in runs.items()}
for name, (rate, commit, _) in middle.items():
    print(f"{name:<30}{rate:>11.0f}{commit:>12.1f}")
rate, commit, pause = middle["fee row locked last"]
print(f"one row by hand: a pause of 0.5 ms took {pause:.2f} ms, 1,000 / ({pause:.2f} + {commit:.1f}) = {1000 / (pause + commit):.0f}")
print(f"the same with a drive that flushes in 1 ms: 1,000 / ({pause:.2f} + 1.0) = {1000 / (pause + 1):.0f}, so 580 a second keep the row busy {58 * (pause + 1):.0f} % of the time")
assert 0.8 < rate * (pause + commit) / 1000 < 1.05
