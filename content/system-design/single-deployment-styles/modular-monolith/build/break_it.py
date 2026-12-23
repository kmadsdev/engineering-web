# Step 3: cross the borders, in a copy of the shop. Run: python3 break_it.py [drawer | slot | round]
import os, shutil, subprocess, sys, tempfile
import check

HERE = os.path.dirname(os.path.abspath(__file__))
WAY = sys.argv[1] if len(sys.argv) > 1 else "drawer"

def change(copy, file, old, new):
    path = os.path.join(copy, "shop", file)
    with open(path) as f:
        text = f.read()
    assert old in text, (file, old)
    with open(path, "w") as f:
        f.write(text.replace(old, new))

ORDER = """import tempfile
from shop import open_house, orders
with tempfile.TemporaryDirectory() as folder:
    db = open_house(folder)
    try:
        print("order 6001:", orders.place(db, 6001, "key rack", "Mill Lane 4"))
    except Exception as error:
        print("order 6001:", type(error).__name__ + ":", error)
    db.close()
"""

with tempfile.TemporaryDirectory() as copy:
    shutil.copytree(os.path.join(HERE, "shop"), os.path.join(copy, "shop"), ignore=shutil.ignore_patterns("__pycache__"))
    if WAY in ("drawer", "round"):               # Tobias opens Anouk's drawer himself
        change(copy, "orders/__init__.py", "if not stock.take(db, item):",
               "if inside.pieces_left(db, item) < 1 or not stock.take(db, item):")
        change(copy, "orders/inside.py", "def count(db):", 'def pieces_left(db, item):\n    return db.execute("SELECT pieces FROM stock.items WHERE item = ?", (item,)).fetchone()[0]\n\ndef count(db):')
    if WAY == "round":                           # and three more ways to cross a border
        change(copy, "orders/__init__.py", "def count(db):", "def quick(db, item):\n    return stock.inside.count(db, item)\n\ndef count(db):")
        change(copy, "shipping/inside.py", "def count(db):", 'def label(db, order):\n    return db.execute("SELECT item, address FROM shipping.parcels JOIN orders.orders USING (order_no) WHERE order_no = ?", (order,)).fetchone()\n\ndef count(db):')
        change(copy, "shipping/__init__.py", "from shop.shipping import inside", "from shop.shipping import inside\nfrom shop.stock.inside import count as pieces_left")
        print("the guard ends with", check.report(check.crossings(copy)))
        sys.exit()
    change(copy, "stock/inside.py", "pieces", "on_shelf")   # Anouk sorts: another name for her column
    print("stock has renamed its column, in its own room only", flush=True)
    subprocess.run([sys.executable, "-c", ORDER], cwd=copy)
