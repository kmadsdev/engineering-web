"""A number is given out before the order can be seen. Two sessions of PostgreSQL 17 and a sync that reads "everything after my last number". Run: python3 gap.py"""
import pg

pg.start("fsync=off")
pg.sql("""DROP TABLE orders;
          CREATE TABLE orders (id bigint GENERATED ALWAYS AS IDENTITY (START 4733) PRIMARY KEY, note text, tx xid8 NOT NULL DEFAULT pg_current_xact_id());
          CREATE INDEX ON orders (tx, id);
          INSERT INTO orders (note) VALUES ('before');""")
anna, ben = pg.Session(), pg.Session()
INSERT = "INSERT INTO orders (note) VALUES ('{}') RETURNING id;"


def line(who, what, answer=""):
    print(f"  {who:<8}{what:<44}{answer}")


def run(sync):
    a = anna.ask("BEGIN; " + INSERT.format("slow")); line("Anna", "BEGIN, INSERT, doesn't commit yet", f"gets {a}")
    b = ben.ask(INSERT.format("quick")); line("Ben", "INSERT, commits at once", f"gets {b}")
    first = sync(); line("sync", "reads what's new", f"finds {first or 'nothing'}")
    anna.ask("COMMIT;"); line("Anna", "COMMIT", f"{a} can be seen now")
    second = sync(); line("sync", "reads what's new", f"finds {second or 'nothing'}")
    return [int(a), int(b)], first + second


last = 4733


def by_id():
    global last
    ids = [int(r[0]) for r in pg.sql(f"SELECT id FROM orders WHERE id > {last} ORDER BY id;")]
    last = max(ids, default=last)
    return ids


print("1. The sync remembers its last id")
written, seen = run(by_id)
missing = sorted(set(written) - set(seen))
print(f"  missing for ever: {missing}\n")
assert missing == [4734]

place = pg.sql("SELECT tx, id FROM orders ORDER BY tx DESC, id DESC LIMIT 1;")[0]


def by_transaction():
    global place
    rows = pg.sql(f"""SELECT tx, id FROM orders WHERE (tx, id) > ('{place[0]}', {place[1]})
                      AND tx < pg_snapshot_xmin(pg_current_snapshot()) ORDER BY tx, id;""")
    place = rows[-1] if rows else place
    return [int(r[1]) for r in rows]


print("2. The sync goes by transaction, and stops in front of the oldest open one")
written, seen = run(by_transaction)
assert seen == written
print("  missing for ever: []")

print("\n3. An export of everything, then the changes. Anna's order is open when the export starts")
a = anna.ask("BEGIN; " + INSERT.format("slow")); line("Anna", "BEGIN, INSERT, doesn't commit yet", f"gets {a}")
b = ben.ask(INSERT.format("quick")); line("Ben", "INSERT, commits at once", f"gets {b}")
newest = pg.sql("SELECT max(id) FROM orders;")[0][0]
oldest = pg.sql("SELECT pg_snapshot_xmin(pg_current_snapshot());")[0][0]
ids = lambda where: {int(r[0]) for r in pg.sql(f"SELECT id FROM orders WHERE {where};")}
export = ids("true"); line("sync", "notes its place, then exports", f"has {a if int(a) in export else 'no ' + a}, has {b}")
anna.ask("COMMIT;"); line("Anna", "COMMIT", f"{a} can be seen now")
for place, where in (("the newest id", f"id > {newest}"), ("the oldest open transaction", f"tx >= '{oldest}'")):
    changes = ids(where)
    print(f"  place = {place}: twice {sorted(export & changes)}, missing for ever {sorted(ids('true') - export - changes)}")
assert ids("true") == export | changes and int(b) in export & changes
