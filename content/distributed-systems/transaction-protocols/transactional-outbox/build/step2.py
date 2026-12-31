# Step 2: order and event in one transaction. A second program, the relay, carries the event to the broker.
from step1 import Dies, database, send, show

SHOP = """CREATE TABLE IF NOT EXISTS orders (id INTEGER PRIMARY KEY);
          CREATE TABLE IF NOT EXISTS outbox (number INTEGER PRIMARY KEY, what TEXT)"""

def place_order(shop, order, dies=None):
    shop.execute("BEGIN IMMEDIATE")
    try:
        shop.execute("INSERT INTO orders VALUES (?)", (order,))
        if dies == "between order and event":
            raise Dies
        shop.execute("INSERT INTO outbox VALUES (?, 'order.created')", (order,))
        shop.execute("COMMIT")
    except BaseException:
        shop.execute("ROLLBACK")                # what a database does with an open transaction when its client is gone
        raise

def relay(shop, broker, dies=None, limit=100):
    rows = shop.execute("SELECT number, what FROM outbox ORDER BY number LIMIT ?", (limit,)).fetchall()
    for number, what in rows:
        if dies == "before it sends":
            raise Dies
        send(broker, number, what)
        if dies == "after it has sent":
            raise Dies
        shop.execute("DELETE FROM outbox WHERE number = ?", (number,))     # only now: the broker has it
    return len(rows)

def new_world(name):
    return (database(name + "-shop.db", SHOP),
            database(name + "-broker.db", "CREATE TABLE messages (number INTEGER, what TEXT)"))

if __name__ == "__main__":
    for moment in ("never", "between order and event", "before it sends", "after it has sent"):
        shop, broker = new_world(moment.replace(" ", "-"))
        for part in (lambda: place_order(shop, 7001, moment), lambda: relay(shop, broker, moment)):
            try:
                part()
            except Dies:
                pass
        relay(shop, broker)                     # the relay is started again
        assert shop.execute("SELECT count(*) FROM outbox").fetchone() == (0,)
        show(f"dies {moment}", shop, broker)
