# Step 4: a room for the bags. All servers keep the carts in one database file. Run: python3 step4.py
import os, sqlite3, tempfile
from step1 import Shop, click, ines, serve
from step3 import Balancer, start

class SharedShop(Shop):
    def cart(self, visitor, thing):             # the only method that changes
        db = sqlite3.connect(os.environ["CARTS"], timeout=10)
        with db:                                # one transaction
            if thing:
                db.execute("INSERT INTO cart VALUES (?, ?)", (visitor, thing))
            rows = db.execute("SELECT thing FROM cart WHERE visitor = ? ORDER BY rowid", (visitor,)).fetchall()
        db.close()
        return [thing for (thing,) in rows]

def room():                                     # an empty store that every server can open
    os.environ["CARTS"] = os.path.join(tempfile.mkdtemp(), "carts.db")
    db = sqlite3.connect(os.environ["CARTS"])
    db.execute("CREATE TABLE cart (visitor TEXT, thing TEXT)")
    db.close()

if __name__ == "__main__":
    room()
    Balancer.fleet = start(SharedShop, 3)
    port = serve(Balancer)
    click(port, "GET", "/cart", "otto")
    ines(port)
