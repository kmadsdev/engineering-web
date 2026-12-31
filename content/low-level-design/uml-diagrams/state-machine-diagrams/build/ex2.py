# Exercise 2: "0 rows" has four reasons. Look again and say which one it was.
import sqlite3
from step2 import ARROWS, answer

db = sqlite3.connect(":memory:", isolation_level=None)
db.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, state TEXT NOT NULL)")
db.execute("INSERT INTO orders VALUES (5018, 'packed'), (5019, 'shipped')")

def fire(order, event, tries=3):
    for _ in range(tries):
        row = db.execute("SELECT state FROM orders WHERE id = ?", (order,)).fetchone()
        if row is None: return "there is no such order"
        after, words = answer(row[0], event)
        if words != "done": return f"{words}, the order is {row[0]}"
        if db.execute("UPDATE orders SET state = ? WHERE id = ? AND state = ?", (after, order, row[0])).rowcount:
            return f"done, the order is {after}"
    return "the order moves too fast, try later"         # somebody else changed it between look and write, three times

for order, event in ((5018, "cancel"), (5018, "cancel"), (5019, "cancel"), (9999, "cancel"), (5018, "cancle")):
    print(order, f"{event:7}", fire(order, event))
