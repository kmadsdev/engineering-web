"""Two sessions of PostgreSQL 17 change one shop's balance at once: Emil pays out 60.00, Lotte refunds 20.00. Run: python3 race.py"""
import time
import pg

pg.start("fsync=off")
emil, lotte = pg.Session(), pg.Session()
EMIL, LOTTE = "Emil", "Lotte"


def fresh():
    pg.sql("""BEGIN; TRUNCATE entry, txn, account RESTART IDENTITY CASCADE;
              INSERT INTO account VALUES (1000, 'owed to shop', 'EUR', -20000), (2000, 'in transit', 'EUR', 20000);
              INSERT INTO txn (business_key, effective_date) VALUES ('opening', '2026-03-13');
              INSERT INTO entry VALUES (1, 1, 2000, 'EUR', 20000), (1, 2, 1000, 'EUR', -20000); COMMIT;""")


def line(who, text, answer=""):
    print(f"  {who:<6}{text:<52}{answer}")


def owed(cents):
    return f"{-int(cents) / 100:.2f}"


READ = "SELECT balance FROM account WHERE id = 1000;"
print("1. Read the number, compute, write the new number")
fresh()
a = emil.ask(READ); line(EMIL, "reads the stored balance", owed(a))
b = lotte.ask(READ); line(LOTTE, "reads the stored balance", owed(b))
lotte.ask(f"UPDATE account SET balance = {int(b) + 2000} WHERE id = 1000;"); line(LOTTE, "writes 200.00 - 20.00", owed(lotte.ask(READ)))
emil.ask(f"UPDATE account SET balance = {int(a) + 6000} WHERE id = 1000;"); line(EMIL, "writes 200.00 - 60.00", owed(emil.ask(READ)))
stored = pg.sql(READ)[0][0]
assert int(stored) == -14000
print(f"  stored {owed(stored)}, true 120.00: Lotte's 20.00 are gone\n")

print("2. Write the change, not the number, and keep the entries")
fresh()


def booking(key, amount):
    return f"""BEGIN; WITH t AS (INSERT INTO txn (business_key, effective_date) VALUES ('{key}', '2026-03-14') RETURNING id)
               INSERT INTO entry SELECT id, l, CASE l WHEN 1 THEN 1000 ELSE 2000 END, 'EUR', CASE l WHEN 1 THEN {amount} ELSE {-amount} END FROM t, generate_series(1, 2) l;
               UPDATE account SET balance = balance + {amount} WHERE id = 1000; UPDATE account SET balance = balance - {amount} WHERE id = 2000;"""


lotte.ask(booking("refund", 2000)); line(LOTTE, "adds 2 entries, balance = balance + 2000", "not committed yet")
emil.send(booking("payout", 6000))
while pg.sql(f"SELECT cardinality(pg_blocking_pids({emil.pid}))")[0][0] == "0":
    time.sleep(0.01)
line(EMIL, "adds 2 entries, balance = balance + 6000", "waits for Lotte's lock")
lotte.ask("COMMIT;"); line(LOTTE, "commits", "lock is free")
emil.answer(); emil.ask("COMMIT;"); line(EMIL, "goes on with the new version of the row, commits", owed(emil.ask(READ)))
stored, summed = pg.sql("SELECT balance, (SELECT sum(amount) FROM entry WHERE account_id = 1000) FROM account WHERE id = 1000")[0]
assert stored == summed == "-12000"
print(f"  stored {owed(stored)}, sum of the entries {owed(summed)}")
