# The clock asks the bank about the first payment. Meanwhile the customer starts a second one.
# Run: python3 attempt.py
import sqlite3

def play(condition):
    db = sqlite3.connect(":memory:", isolation_level=None)
    db.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, state TEXT, attempt INTEGER)")
    db.execute("INSERT INTO orders VALUES (5018, 'paying', 1)")
    seen = db.execute("SELECT attempt FROM orders WHERE id = 5018").fetchone()[0]      # the clock looks, then asks the bank
    db.execute("UPDATE orders SET state = 'placed' WHERE id = 5018 AND state = 'paying'")                     # declined
    db.execute("UPDATE orders SET state = 'paying', attempt = attempt + 1 WHERE id = 5018 AND state = 'placed'")   # pay again
    n = db.execute(f"UPDATE orders SET state = 'placed' WHERE id = 5018 AND {condition}", {"seen": seen}).rowcount # the clock's timeout
    print(f"{condition:43} changed {n}, now", *db.execute("SELECT state, 'attempt', attempt FROM orders").fetchone())
    return n

assert play("state = 'paying'") == 1
assert play("state = 'paying' AND attempt = :seen") == 0
