# Step 1: an order goes into one database, its message into another. The program dies between the two.
import os, sqlite3, tempfile

folder = tempfile.TemporaryDirectory()

def database(name, tables):                     # every call is a connection of its own, as from another program
    db = sqlite3.connect(os.path.join(folder.name, name), isolation_level=None)
    db.executescript(tables)
    return db

class Dies(Exception):                          # stands for a crash: nothing after this line happens
    pass

def save_order(shop, order):
    shop.execute("INSERT INTO orders VALUES (?)", (order,))

def send(broker, number, what):
    broker.execute("INSERT INTO messages VALUES (?, ?)", (number, what))

def new_world(name):
    shop = database(name + "-shop.db", "CREATE TABLE orders (id INTEGER PRIMARY KEY)")
    broker = database(name + "-broker.db", "CREATE TABLE messages (number INTEGER, what TEXT)")
    return shop, broker

def show(title, shop, broker):
    orders = [n for (n,) in shop.execute("SELECT id FROM orders")]
    messages = [n for (n,) in broker.execute("SELECT number FROM messages")]
    print(f"{title:30} orders {str(orders):7} messages {str(messages):13}",
          "fine" if set(orders) == set(messages) else "TORN APART")

if __name__ == "__main__":
    steps = {"order": lambda s, b: save_order(s, 7001), "message": lambda s, b: send(b, 7001, "order.created")}
    for first, second in (("order", "message"), ("message", "order")):
        for dies in (False, True):
            shop, broker = new_world(f"{first}-{dies}")
            try:
                steps[first](shop, broker)
                if dies:
                    raise Dies
                steps[second](shop, broker)
            except Dies:
                pass
            show(f"{first} first{', then it dies' if dies else ''}", shop, broker)
