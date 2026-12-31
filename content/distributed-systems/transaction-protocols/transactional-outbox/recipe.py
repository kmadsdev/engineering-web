# Runs simple.sql, outbox.sql and days.sql on a real PostgreSQL, with what can go wrong in between. Run: python3 recipe.py
import os, re
import pg

here = os.path.dirname(os.path.abspath(__file__))
text = lambda name: open(os.path.join(here, name)).read()
parts = dict(re.findall(r"^-- (\w+): .*?\n(.*?)(?=^-- \w+: |\Z)", text("outbox.sql") + "\n" + text("days.sql"), re.M | re.S))
home = pg.start(); db, second, late = pg.Conn(home), pg.Conn(home), pg.Conn(home)
for conn in (db, second, late):
    conn.q("SET client_min_messages = error")
def fails(sql, conn=db):
    try:
        conn.q(sql)
    except RuntimeError as error:
        conn.q("ROLLBACK")
        return str(error).splitlines()[0]
    raise AssertionError("this should have failed")

simple = text("simple.sql")
db.q(simple); print("simple.sql:", db.q("SELECT number, order_id, type FROM outbox")[0])
print("the same order again:", fails(simple[simple.index("BEGIN;"):]), "| events:", db.one("SELECT count(*) FROM outbox"))
db.q("DROP TABLE orders, outbox")

print("outbox.sql")
db.q(parts["table"]); db.q(parts["shop"]); db.q(parts["shop"].replace("7001", "7002"))
def follow(table="outbox"):
    rows = db.q(parts["follow"].replace("FROM outbox", "FROM " + table))
    if rows:
        db.q(parts["keep"].replace("$1", f"'{rows[-1][0]}'").replace("$2", rows[-1][1]))
    return [r[4] + " " + r[6] for r in rows]
print("the reader with a bookmark gets", follow(), "and then", follow(), "| behind by", db.one(parts["behind"]), "s")
begin, lock, look = re.sub(r"--.*", "", parts["take"]).split(";")[:3]
other = lambda sql: sql.replace("73, 0", "73, 1").replace("= 0", "= 1")
db.q(begin); second.q(begin); late.q(begin)
got = [(name, conn.one(l), conn.q(q)) for name, conn, l, q in (("relay 1, lane 0", db, lock, look), ("relay 2, lane 1", second, other(lock), other(look)))]
print(" | ".join(f"{name}: {has} {[r[3] for r in rows]}" for name, has, rows in got), "| relay 3, lane 0:", late.one(lock))
late.q("ROLLBACK")
for conn, rows in ((db, got[0][2]), (second, got[1][2])):
    conn.q(parts["send"].replace("$1", "'{" + ",".join(r[0] for r in rows) + "}'"))
print("rows left:", db.one("SELECT count(*) FROM outbox"), "| the alarm says", db.one(parts["alarm"]), "s")

print("days.sql")
db.q(parts["days"])
insert = "INSERT INTO outbox_days (aggregate_type, aggregate_id, version, type, payload, created_at) VALUES ('order', '{}', 1, 'order.created', '{{}}', '{} 12:00')"
db.q(insert.format(7003, "2026-12-30")); late.q("BEGIN; " + insert.format(7004, "2026-12-30")); db.q(insert.format(7005, "2026-12-31"))
print("the reader gets", follow("outbox_days"), "while 7004 is open")
steps = [s for s in re.sub(r"--.*", "", parts["drop"]).split(";") if s.strip()]
print("drop the 30th:", fails(";".join(steps[:3])))
late.q("COMMIT")
def drop():
    db.q(";".join(steps[:3])); need = db.one(steps[3])
    db.q("ROLLBACK" if need != "0" else ";".join(steps[4:]))
    return f"{need} reader still needs it" if need != "0" else "done"
print("7004 is committed. Drop the 30th:", drop())
print("the reader gets", follow("outbox_days"), "| drop the 30th:", drop())
print("an event on January 1:", fails(insert.format(7006, "2027-01-01")))
