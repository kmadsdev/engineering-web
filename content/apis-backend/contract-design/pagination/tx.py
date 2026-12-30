"""The table for the safe sync: does the recipe hold, and what does its index cost? PostgreSQL 17. Run: python3 tx.py"""
import pg

pg.start("fsync=off", "autovacuum=off")
one = lambda query: pg.sql(query)[0][0]
pg.sql("""ALTER TABLE orders SET (fillfactor = 50);
          INSERT INTO orders SELECT n, 817 + n % 2, timestamptz '2026-01-01 00:00Z' + n * interval '20 s', 'paid', 12990, 'x' FROM generate_series(1, 10000) n;""")


def edits():
    """1,000 edits of an order. How many could leave the indexes alone?"""
    pg.sql("SELECT pg_stat_reset(); VACUUM orders;")
    pg.sql("UPDATE orders SET status = 'sent' WHERE id % 10 = 3; SELECT pg_stat_force_next_flush();")
    return one("SELECT n_tup_hot_upd FROM pg_stat_user_tables WHERE relname = 'orders';")


print("edits that touch no index, before:", edits(), "of 1000")
file = "SELECT pg_relation_filenode('orders');"
before = one(file)
pg.sql((pg.HERE / "tx.sql").read_text())
print("table rewritten:", one(file) != before, "  different tx in the old orders:", one("SELECT count(DISTINCT tx) FROM orders;"))
print("edits that touch no index, after: ", edits(), "of 1000")
place = one("SELECT max(tx::text::bigint) FROM orders;")
pg.sql("UPDATE orders SET status = 'paid' WHERE id IN (4705, 4706);")                  # nobody thinks of tx here
new = pg.sql(f"SELECT id FROM orders WHERE shop_id = 818 AND (tx, id) > ('{place}', 10000) AND tx < pg_snapshot_xmin(pg_current_snapshot()) ORDER BY tx, id;")
print("edited: 4705 of shop 818 and 4706 of shop 817. The sync of shop 818 gets", [int(r[0]) for r in new])
assert new == [["4705"]]
plan = " ".join(r[0] for r in pg.sql(f"SET enable_seqscan = off; EXPLAIN SELECT id FROM orders WHERE shop_id = 818 AND (tx, id) > ('{place}', 10000) AND tx < pg_snapshot_xmin(pg_current_snapshot()) ORDER BY tx, id LIMIT 100;"))
assert "orders_by_tx" in plan and "Sort" not in plan
