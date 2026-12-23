"""Step 4: the storm and the night. A second board is built beside the first, compared with the book, and then switched."""
import hashlib, json
from step1 import list_from_book, open_book, place, ship
from step2 import BOARD, apply, list_from_board, project, reached

def rebuild(db, new="my_orders_v2"):
    db.execute(f"CREATE TABLE {new} (order_id INTEGER PRIMARY KEY, customer_id INTEGER, status TEXT, total_cents INTEGER, names TEXT, tracking TEXT)")
    db.execute(f"CREATE INDEX by_customer_v2 ON {new} (customer_id, order_id)")
    db.execute("INSERT INTO checkpoint VALUES (?, 0)", (new,))      # its own checkpoint: line 1 of the book
    return new

def switch(db, new="my_orders_v2"):                                 # one short transaction, readers see the old or the new
    db.executescript(f"""BEGIN; ALTER TABLE my_orders RENAME TO my_orders_old; ALTER TABLE {new} RENAME TO my_orders;
        UPDATE checkpoint SET board = 'my_orders_old' WHERE board = 'my_orders'; UPDATE checkpoint SET board = 'my_orders' WHERE board = '{new}'; COMMIT;""")

def compare(db, board="my_orders"):                                 # the nightly comparison, straight from the tables
    truth = {r[0]: r[1:] for r in db.execute("""SELECT o.order_id, o.customer_id, o.status, o.total_cents, s.tracking
        FROM orders o LEFT JOIN shipments s USING (order_id)
        WHERE NOT EXISTS (SELECT 1 FROM events e WHERE e.order_id = o.order_id AND e.seq > ?)""", (reached(db, board),))}   # younger than the board: not its fault
    shown = {r[0]: r[1:] for r in db.execute(f"SELECT order_id, customer_id, status, total_cents, tracking FROM {board}")}
    return {"missing": sorted(truth.keys() - shown.keys()), "wrong": sorted(o for o in truth.keys() & shown.keys() if truth[o] != shown[o])}

if __name__ == "__main__":
    db = open_book()
    db.executescript(BOARD)
    for i in range(1, 1001):
        place(db, i, 1 + i % 50, 100 * i, [4711, 88])
        if i % 2: ship(db, i, f"MA-{i}")
    while project(db): pass
    db.execute("DELETE FROM my_orders WHERE order_id = 500")        # damage that no error message ever told
    db.execute("UPDATE my_orders SET status = 'placed' WHERE order_id = 777")
    print("old board:", compare(db))
    new, rounds = rebuild(db), 1
    while project(db, new) == 100:                                  # a round that isn't full: the end of the book is reached
        place(db, 1000 + rounds, 7, 4900, [88])                     # the shop stays open: an order after each 100 lines
        rounds += 1
    print("new board: line", reached(db, new), "after", rounds, "rounds", compare(db, new))
    switch(db)
    print("customer 7 sees", len(list_from_board(db, 7)), "of", len(list_from_book(db, 7)), "orders, 20 to a page")
    place(db, 2000, 8, 4900, [88])                                  # one more order, and both boards are fed: the way back stays open
    project(db), project(db, "my_orders_old")
    print("after the switch: new board at line", reached(db), "and old board at line", reached(db, "my_orders_old"), compare(db, "my_orders_old"))
