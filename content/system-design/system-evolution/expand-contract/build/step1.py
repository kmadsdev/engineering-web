# Step 1: one program, one table, and a column that changes its form
import sqlite3
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT)")
db.execute("INSERT INTO customers VALUES (88213, 'Ana Maria Silva')")

def program():
    return db.execute("SELECT name FROM customers WHERE id = 88213").fetchone()[0]

print("before:", program())
db.execute("ALTER TABLE customers RENAME COLUMN name TO full_name")
try:
    print("after: ", program())
except sqlite3.OperationalError as error:
    print("after:  error,", error)
