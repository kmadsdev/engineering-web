# Exercise 2: two tabs, one cart. Run: python3 answer2.py
import json, sqlite3

db = sqlite3.connect(":memory:", isolation_level=None)
db.execute("create table carts (id text primary key, cart text, version integer)")

def load(): 
    cart, version = db.execute("select cart, version from carts where id = 'nadia'").fetchone()
    return json.loads(cart), version

def save(cart, version):                        # only if nobody was faster. Says if it worked
    return db.execute("update carts set cart = ?, version = version + 1 where id = 'nadia' and version = ?",
                      [json.dumps(cart), version]).rowcount == 1

def two_tabs(careful):
    db.execute("insert or replace into carts values ('nadia', '{}', 0)")
    tabs = [("glass", *load()), ("bowl", *load())]                  # both read before one of them writes
    for item, cart, version in tabs:
        cart[item] = 1
        if careful:
            while not save(cart, version):
                cart, version = load(); cart[item] = 1              # read again, put it in again
        else: db.execute("update carts set cart = ?", [json.dumps(cart)])
    return load()[0]

print("without a version", two_tabs(False))
print("with a version   ", two_tabs(True))
