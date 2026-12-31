# Five small plays on a real PostgreSQL: two relays, a relay that dies, two orders of writing, two orders of reading,
# and who holds the reader back. Run: python3 relays.py
import threading, time
import pg

home = pg.start("max_prepared_transactions=2")
db, a, b, c = (pg.Conn(home) for _ in range(4))
db.q("""CREATE TABLE orders (id bigint PRIMARY KEY, status text); INSERT INTO orders VALUES (7001, 'new');
        CREATE TABLE outbox (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, order_id bigint, what text,
                             xid xid8 NOT NULL DEFAULT pg_current_xact_id()); CREATE TABLE other (x int)""")
db.q("CREATE DATABASE elsewhere")
event = lambda order, what: f"INSERT INTO outbox (order_id, what) VALUES ({order}, '{what}')"
text = lambda rows: ", ".join(f"{o} {w}" for o, w in rows) or "nothing"
TAKE = "SELECT order_id, what FROM outbox {} ORDER BY id LIMIT 3 FOR UPDATE SKIP LOCKED"

def fresh():
    db.q("TRUNCATE outbox RESTART IDENTITY; UPDATE orders SET status = 'new'")

print("1  Two relays, three rows each")
for order, what in ((7001, "created"), (7002, "created"), (7003, "created"), (7001, "paid"), (7002, "paid"), (7003, "paid")):
    db.q(event(order, what))
a.q("BEGIN"); b.q("BEGIN")
print("   relay A holds  ", text(a.q(TAKE.format(""))))
second = b.q(TAKE.format(""))
print("   relay B holds  ", text(second), "\n   B sends first: 'paid' arrives before 'created'")
a.cut(); b.q("ROLLBACK")
deadline = time.time() + 5
while len(rows := c.q(TAKE.format(""))) < 3 or rows[0] != ["7001", "created"]:
    assert time.time() < deadline; time.sleep(0.01)
print("2  A dies. Its rows are free again:", text(rows))
a = pg.Conn(home)
print("   One lane per relay, by order number")
for name, conn in (("A", a), ("B", b)):
    conn.q("BEGIN")
    lane = next(n for n in (0, 1) if conn.one(f"SELECT pg_try_advisory_xact_lock(73, {n})") == "t")
    print(f"   relay {name}, lane {lane}:", text(conn.q(TAKE.format(f"WHERE order_id % 2 = {lane}"))))
a.q("ROLLBACK"); b.q("ROLLBACK")

print("3  Two programs change order 7001 at the same time")
fresh(); a.q("BEGIN; " + event(7001, "paid")); b.q("BEGIN; " + event(7001, "canceled"))
b.q("UPDATE orders SET status = 'canceled' WHERE id = 7001; COMMIT"); a.q("UPDATE orders SET status = 'paid' WHERE id = 7001; COMMIT")
print("   event first, order second:  order is", db.one("SELECT status FROM orders") + ", events say", text(db.q("SELECT order_id, what FROM outbox ORDER BY id")))
fresh(); a.q("BEGIN; UPDATE orders SET status = 'canceled' WHERE id = 7001")
th = threading.Thread(target=b.q, args=("BEGIN; UPDATE orders SET status = 'paid' WHERE id = 7001; " + event(7001, "paid") + "; COMMIT",))
th.start()
while db.one("SELECT count(*) FROM pg_stat_activity WHERE wait_event_type = 'Lock'") == "0": time.sleep(0.01)
a.q(event(7001, "canceled") + "; COMMIT"); th.join()
print("   order first, event second:  order is", db.one("SELECT status FROM orders") + ", events say", text(db.q("SELECT order_id, what FROM outbox ORDER BY id")))

print("4  Three bookmarks. X writes something early and its event late, Y the other way around")
OLD = "xid < pg_snapshot_xmin(pg_current_snapshot())"
fresh(); a.q("BEGIN; INSERT INTO other VALUES (1)"); b.q("BEGIN; " + event(7001, "created")); a.q(event(7002, "created") + "; COMMIT")
one = db.q(f"SELECT id, order_id, what, xid FROM outbox WHERE {OLD} ORDER BY id")
b.q("COMMIT")
two = db.q(f"SELECT order_id, what FROM outbox WHERE id > {one[-1][0]} AND {OLD} ORDER BY id")
three = db.q(f"SELECT order_id, what FROM outbox WHERE (xid, id) > ('{one[-1][3]}'::xid8, {one[-1][0]}) AND {OLD} ORDER BY xid, id")
print("   first look:", text(r[1:3] for r in one), "| second look, id > last:", text(two), "| (xid, id) > last:", text(three))
assert text(two) == "nothing" and text(three) == "7001 created"
fresh(); a.q("BEGIN; INSERT INTO other VALUES (1)")
b.q("BEGIN; UPDATE orders SET status = 'paid' WHERE id = 7001; " + event(7001, "paid") + "; COMMIT")
a.q("UPDATE orders SET status = 'canceled' WHERE id = 7001; " + event(7001, "canceled") + "; COMMIT")
print("   paid, then canceled. By (xid, id):", text(db.q(f"SELECT order_id, what FROM outbox WHERE {OLD} ORDER BY xid, id")))

print("5  Who holds back a reader that waits for older transactions?")
far = pg.Conn(home, "elsewhere"); far.q("CREATE TABLE t (x int)")
for name, conn, begin, end in (("a report that only reads", a, "BEGIN ISOLATION LEVEL REPEATABLE READ; SELECT count(*) FROM orders", "COMMIT"),
                               ("an import that writes", a, "BEGIN; INSERT INTO other VALUES (1)", "COMMIT"),
                               ("a write in another database", far, "BEGIN; INSERT INTO t VALUES (1)", "COMMIT"),
                               ("a prepared transaction", a, "BEGIN; INSERT INTO other VALUES (1); PREPARE TRANSACTION 'p'", "COMMIT PREPARED 'p'")):
    fresh(); conn.q(begin); db.q(event(7001, "created"))
    print(f"   {name:28}", "the event waits" if db.one(f"SELECT count(*) FROM outbox WHERE {OLD}") == "0" else "the event is read at once")
    conn.q(end)
