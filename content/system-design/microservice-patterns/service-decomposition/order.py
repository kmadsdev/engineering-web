# One order, two cuts. A clock, a counter, and a crossing that fails.  
# Run: python3 order.py      python3 order.py crossings
import sqlite3, sys

WORK, STATEMENT, WAY, COMMIT = 4.0, 0.5, 0.25, 5.0    # ms: one of five pieces of work, one statement, one way, one commit
GOOD, ORDERS = 0.999, 200_000                # a service answers 99.9 % of its calls; orders a day
STEPS = ["read the basket", "read the prices", "take 1 kettle", "write the order"]

def clock(layers):
    """By layers each step crosses the network twice, and each of the two writes is a commit of its own."""
    t, rows = 0.0, []
    for i, step in enumerate(STEPS):
        t += WORK
        rows.append((t, step))
        t += STATEMENT + (2 * WAY if layers else 0) + (COMMIT if i == 3 or layers and i == 2 else 0)
    return t + WORK, rows

def place(one_side, fails):
    """Kettles start at 7. Returns kettles and orders after one click."""
    db = sqlite3.connect(":memory:", isolation_level=None)
    db.executescript("CREATE TABLE stock(n INT); INSERT INTO stock VALUES (7); CREATE TABLE orders(id INT)")
    try:
        if one_side:
            db.execute("BEGIN")              # both statements belong to one transaction
        db.execute("UPDATE stock SET n = n - 1 WHERE n > 0")      # by layers each call is its own transaction
        if fails:
            raise ConnectionError("the fourth crossing gets no answer")
        db.execute("INSERT INTO orders VALUES (6200)")
        if one_side:
            db.execute("COMMIT")
    except ConnectionError:
        if one_side:
            db.execute("ROLLBACK")
    return db.execute("SELECT (SELECT n FROM stock), (SELECT count(*) FROM orders)").fetchone()

def table():
    print("crossings  added ms  all answer  orders hit a day")
    for n in (0, 1, 2, 4, 8, 40):
        print(f"{n:9} {n * 2 * WAY:9.1f} {GOOD ** n:11.2%} {ORDERS * (1 - GOOD ** n):17,.0f}")

if __name__ == "__main__" and sys.argv[1:] == ["crossings"]:
    table()
elif __name__ == "__main__":
    (slow, a), (fast, b) = clock(True), clock(False)
    assert slow == 5 * 4 + 4 * 0.5 + 4 * 0.5 + 2 * 5 and fast == 5 * 4 + 4 * 0.5 + 5
    print("by layers  by capability")
    for (t, step), (u, _) in zip(a, b):
        print(f"{t:6.1f} ms {u:11.1f} ms   {step}")
    print(f"{slow:6.1f} ms {fast:11.1f} ms   answer to the customer")
    print("\nwhen the last step fails      kettles  orders")
    for name, one_side in (("by layers", False), ("by capability", True)):
        print("{:28} {:8} {:7}".format(name, *place(one_side, True)))
    print(f"\nkettle taken and no order: {ORDERS} x 0.999^3 x 0.001 = {ORDERS * GOOD ** 3 * (1 - GOOD):.0f} a day")
