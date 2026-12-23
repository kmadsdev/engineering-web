# Step 1: one kitchen. Three functions, one program, one database. Run: python3 step1.py
import sqlite3

db = sqlite3.connect(":memory:", isolation_level=None)
db.executescript("""CREATE TABLE stock(item TEXT PRIMARY KEY, left INT CHECK (left >= 0));
                    CREATE TABLE payments(order_id INT, cents INT);
                    CREATE TABLE orders(order_id INT PRIMARY KEY, state TEXT);
                    INSERT INTO stock VALUES ('kettle', 10);""")

def reserve(item, n): db.execute("UPDATE stock SET left = left - ? WHERE item = ?", (n, item))
def charge(order_id, cents, crash=False):
    db.execute("INSERT INTO payments VALUES (?, ?)", (order_id, cents))
    if crash: raise RuntimeError("the payment code crashed")

def order(order_id, crash=False):
    db.execute("BEGIN")
    try:
        db.execute("INSERT INTO orders VALUES (?, 'PAID')", (order_id,))
        reserve("kettle", 1)
        charge(order_id, 1990, crash)
        db.execute("COMMIT")
    except RuntimeError as error:
        db.execute("ROLLBACK")
        print(f"order {order_id}: {error}, everything is taken back")

def show(): print({t: db.execute(f"SELECT * FROM {t}").fetchall() for t in ("orders", "stock", "payments")})

if __name__ == "__main__":
    order(8001); show()
    order(8002, crash=True); show()
