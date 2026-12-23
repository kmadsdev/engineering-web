# Step 5: a reader that can see an event twice and still adds the points once.
import os, sqlite3, sys
import step1
from step2 import Reader, publish

class PowerCut(Exception):
    pass

db = sqlite3.connect(os.path.join(step1.FOLDER, "loyalty.db"), isolation_level=None)
db.execute("CREATE TABLE points (customer INTEGER PRIMARY KEY, total INTEGER)")
db.execute("CREATE TABLE done (event TEXT PRIMARY KEY)")

def add_points(event):
    who, points = event["data"]["customer"], event["data"]["cents"] // 100
    db.execute("INSERT INTO points VALUES (?, ?) ON CONFLICT (customer) DO UPDATE SET total = total + ?", (who, points, points))

def careless(event):
    add_points(event)

def careful(event):
    db.execute("BEGIN IMMEDIATE")
    new = db.execute("INSERT OR IGNORE INTO done VALUES (?)", (event["id"],)).rowcount
    if new:
        add_points(event)
    db.execute("COMMIT")                   # the number of the event and the points: both or none
    if not new:
        print("   loyalty: seen before, nothing added:", event["id"])

def crash_before_the_bookmark(reader):
    move = reader.move
    def cut(number):
        reader.move = move                 # only once
        raise PowerCut
    reader.move = cut

if __name__ == "__main__":
    work = careless if sys.argv[1:] == ["careless"] else careful
    loyalty = Reader("loyalty", "Customers", work)
    publish("OrderPlaced", 8412907, customer=88213, cents=7900)
    crash_before_the_bookmark(loyalty)
    try:
        loyalty.run()
    except PowerCut:
        print("   loyalty stops after the work and before the bookmark, which says", loyalty.bookmark())
    loyalty.run()                          # started again, it reads the same event again
    print("   points of customer 88213 for 79.00:", db.execute("SELECT total FROM points").fetchone()[0])
