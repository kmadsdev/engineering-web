# Step 2: the order book. The order and its errand are written down together, and then the customer gets the slip.
import os, sqlite3, tempfile
from step1 import *

temporary = tempfile.TemporaryDirectory()                          # gone when the program ends
folder = os.environ.get("BOOK", temporary.name)                    # or a folder of yours, which stays

def book(): return sqlite3.connect(os.path.join(folder, "book.db"), isolation_level=None, timeout=5)

book().executescript("""
    CREATE TABLE IF NOT EXISTS orders (id INTEGER PRIMARY KEY, name TEXT, state TEXT, receipt TEXT);
    CREATE TABLE IF NOT EXISTS errands(order_id INTEGER, tries INTEGER DEFAULT 0, not_before REAL DEFAULT 0);""")

def write_down(order, name):
    db = book()
    db.execute("BEGIN IMMEDIATE")
    db.execute("INSERT INTO orders VALUES (?, ?, 'confirmed', 'pending')", (order, name))
    db.execute("INSERT INTO errands(order_id) VALUES (?)", (order,))
    db.execute("COMMIT")                                           # both or neither. From here on the slip is honest

def sell(order, name):
    log(f"{name}, order {order}: hello")
    stock_and_card()
    write_down(order, name)
    log(f"{name}, order {order}: here's your slip")

if __name__ == "__main__":
    open_shop(sell)
    print("orders ", book().execute("SELECT * FROM orders").fetchall())
    print("errands", book().execute("SELECT order_id FROM errands").fetchall())
