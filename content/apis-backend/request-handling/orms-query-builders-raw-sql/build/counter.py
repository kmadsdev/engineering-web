# Two buyers, five kettles: read and write back, or let the database count.   python3 counter.py
import sqlite3

def shop():
    con = sqlite3.connect(":memory:", isolation_level=None)
    con.execute("CREATE TABLE products (id INTEGER PRIMARY KEY, stock INTEGER)")
    con.execute("INSERT INTO products VALUES (1, 5)")
    return con

def stock(con):
    return con.execute("SELECT stock FROM products WHERE id = 1").fetchone()[0]

con = shop()
ana, ben = stock(con), stock(con)                # both load the product: 5
con.execute("UPDATE products SET stock = ? WHERE id = 1", (ana - 1,))
con.execute("UPDATE products SET stock = ? WHERE id = 1", (ben - 1,))
print("product.stock -= 1, twice:", stock(con))

con = shop()
TAKE = "UPDATE products SET stock = stock - 1 WHERE id = 1 AND stock > 0"
sold = [con.execute(TAKE).rowcount for buyer in range(7)]
print("SET stock = stock - 1, seven buyers:", stock(con), "left, rows changed:", sold)
assert sum(sold) == 5 and stock(con) == 0
