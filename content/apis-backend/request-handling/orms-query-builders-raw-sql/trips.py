"""The page with 100 orders and their customers, loaded in three ways, over five distances. Run it alone: python3 trips.py"""
import statistics, time
from pg import SHOP, Server
ORDERS = "SELECT id, customer_id, address, status, total_cents, version FROM orders WHERE status = 'open' ORDER BY id"

def lazy(db):
    return [db.run("SELECT id, name, country FROM customers WHERE id = $1", order[1])[0][1] for order in db.run(ORDERS)]

def second(db):
    orders = db.run(ORDERS)
    marks = ", ".join(f"${i + 1}" for i in range(len(orders)))
    names = {row[0]: row[1] for row in db.run(f"SELECT id, name, country FROM customers WHERE id IN ({marks})", *[o[1] for o in orders])}
    return [names[order[1]] for order in orders]

def join(db):
    return [row[7] for row in db.run("SELECT o.id, o.customer_id, o.address, o.status, o.total_cents, o.version, c.id, c.name, c.country "
                                     "FROM orders o JOIN customers c ON c.id = o.customer_id WHERE o.status = 'open' ORDER BY o.id")]
if __name__ == "__main__":
    server = Server()
    server.script(SHOP)
    db = server.connect()
    assert lazy(db) == second(db) == join(db) and len(set(join(db))) == 100
    print("PostgreSQL 17, 100 orders of 100 customers, median in ms of 21 pages (lazy) and 101 pages (others)")
    print("added round trip   101 statements   2 statements   1 join")
    for delay in (0, 0.1, 0.5, 1, 5):
        db.delay, cells = delay / 1000, []
        for way in (lazy, second, join):
            times = []
            for _ in range(24 if way is lazy else 104):
                start = time.perf_counter()
                way(db)
                times.append((time.perf_counter() - start) * 1000)
            cells.append(statistics.median(times[3:]))
        print(f"{delay:6} ms {cells[0]:22.2f} {cells[1]:14.2f} {cells[2]:11.2f}")
    for way in (lazy, second, join):
        db.trips = db.sent = db.received = 0
        way(db)
        print(f"{way.__name__:7} {db.trips:4} trips, {db.sent:7,} bytes sent, {db.received:7,} received")
