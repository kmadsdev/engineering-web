# Step 3: the cart is on the board, in a database for all waiters. Run: python3 step3.py
import json, os, secrets, sqlite3, sys, tempfile
from step1 import ask, go_home, hire, order, serve

class Board:
    def __init__(self, file):
        self.db = sqlite3.connect(file, isolation_level=None)       # every statement is its own commit
        self.db.execute("create table if not exists carts (id text primary key, cart text)")
    def load(self, cookie):
        row = self.db.execute("select cart from carts where id = ?", [cookie]).fetchone()
        return json.loads(row[0]) if row else {}
    def save(self, cookie, cart):
        cookie = cookie or secrets.token_hex(16)                    # 16 random bytes, nobody can guess them
        self.db.execute("insert or replace into carts values (?, ?)", [cookie, json.dumps(cart)])
        return cookie

if __name__ == "__main__":
    if sys.argv[1:2] == ["serve"]: serve(Board(sys.argv[2]))
    with tempfile.TemporaryDirectory() as folder:
        file = os.path.join(folder, "board.db")
        paulo, amina = hire(__file__, file), hire(__file__, file)
        cart, cookie = order(paulo)
        print("the cookie is", len(cookie), "characters long, whatever is in the cart")
        print("Amina is asked", ask(amina, "GET", "/", cookie)[0])
        go_home(paulo); go_home(amina)
        paulo = hire(__file__, file)
        print("everybody new ", ask(paulo, "GET", "/", cookie)[0])
        go_home(paulo)
