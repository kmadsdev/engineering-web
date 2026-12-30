"""What crosses the wire: lists that multiply each other, and columns that nobody looks at. Run it alone: python3 rows.py"""
import json, statistics, time
from pg import SHOP, Server
server = Server()
server.script(SHOP)
filler = ", ".join(f"c{i:02} text NOT NULL DEFAULT 'some twenty letters.'" for i in range(6, 61))
server.script(f"""CREATE TABLE products (id bigint PRIMARY KEY, name text, price_cents int, stock int, status text, {filler});
INSERT INTO products (id, name, price_cents, stock, status) SELECT i, 'Kettle ' || i, 1990, i % 50, 'on sale' FROM generate_series(1, 100000) i; VACUUM ANALYZE;""")
db = server.connect(0.0005)                      # 0.5 ms from the program to its database
IDS = "(SELECT id FROM orders WHERE status = 'open')"

def product():                                   # 3 items x 4 events in every order
    page = {}
    for order, address, item, sku, event, what in db.run(
            "SELECT o.id, o.address, i.id, i.sku, e.id, e.what FROM orders o JOIN items i ON i.order_id = o.id "
            "JOIN events e ON e.order_id = o.id WHERE o.status = 'open'"):
        items, events = page.setdefault(order, ({}, {}))
        items[item], events[event] = sku, what   # each value arrives several times, the dict keeps one
    return {order: (sorted(i.values()), sorted(e.values())) for order, (i, e) in page.items()}

def apart():
    page = {row[0]: ([], []) for row in db.run("SELECT id, address FROM orders WHERE status = 'open'")}
    for order, id, sku in db.run(f"SELECT order_id, id, sku FROM items WHERE order_id IN {IDS}"): page[order][0].append(sku)
    for order, id, what in db.run(f"SELECT order_id, id, what FROM events WHERE order_id IN {IDS}"): page[order][1].append(what)
    return {order: (sorted(i), sorted(e)) for order, (i, e) in page.items()}

def as_json():                                   # the database packs each list into one field
    return {row[0]: (sorted(json.loads(row[2])), sorted(json.loads(row[3]))) for row in db.run(
        "SELECT o.id, o.address, (SELECT json_agg(sku) FROM items WHERE order_id = o.id), "
        "(SELECT json_agg(what) FROM events WHERE order_id = o.id) FROM orders o WHERE o.status = 'open'")}

def measure(name, way):
    times = []
    for _ in range(24):
        db.trips = db.received = 0
        start = time.perf_counter()
        way()
        times.append((time.perf_counter() - start) * 1000)
    print(f"{name:28} {db.trips:2} trips {db.received:9,} B {statistics.median(times[3:]):7.2f} ms")

assert product() == apart() == as_json()
print("100 orders with 3 items and 4 events each")
measure("one join, 1,200 rows", product)
measure("three statements, 800 rows", apart)
measure("one statement, lists as JSON", as_json)
print("100 products of 60 columns")
measure("SELECT all 60 columns", lambda: db.run("SELECT * FROM products WHERE id <= 100"))
measure("SELECT the 5 on the screen", lambda: db.run("SELECT id, name, price_cents, stock, status FROM products WHERE id <= 100"))
print("100 orders become 'packed'")
def one_by_one():
    db.run("BEGIN")
    for i in range(1001, 1101): db.run("UPDATE orders SET status = 'packed', version = version + 1 WHERE id = $1", i)
    db.run("COMMIT")
measure("one UPDATE for each", one_by_one)
measure("one UPDATE for all", lambda: db.run("UPDATE orders SET status = 'packed', version = version + 1 WHERE id BETWEEN 1001 AND 1100"))
