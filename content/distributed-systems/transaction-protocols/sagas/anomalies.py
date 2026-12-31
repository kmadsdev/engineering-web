# Three ways in which trips disturb each other between two steps, and the cure for each. Run: python3 anomalies.py
import sqlite3

def rooms(free):
    db = sqlite3.connect(":memory:", isolation_level=None)
    db.execute("CREATE TABLE hotel (free INT, held INT, price INT, version INT)")
    db.execute("INSERT INTO hotel VALUES (?, 0, 480, 7)", (free,))
    return db, lambda what: db.execute(f"SELECT {what} FROM hotel").fetchone()[0]

def lost_update(cure):
    db, get = rooms(5)
    before = get("free")                                        # 311 remembers 5
    db.execute("UPDATE hotel SET free = free - 1")              # 311 books
    db.execute("UPDATE hotel SET free = free - 1")              # 312 books, and stays
    if cure:
        db.execute("UPDATE hotel SET free = free + 1")          # 311 gives one room back
    else:
        db.execute("UPDATE hotel SET free = ?", (before,))      # 311 puts "the old state" back
    return f"{get('free')} rooms free, 1 of 5 is taken", get("free") == 4

def dirty_read(cure):
    db, get = rooms(1)
    db.execute("UPDATE hotel SET free = 0, held = 1" if cure else "UPDATE hotel SET free = 0")
    answer = "sold out" if get("free + held") == 0 else "wait"  # 312 asks while 311 is on its way
    db.execute("UPDATE hotel SET free = 1, held = 0")           # 311 turns around
    if answer == "wait" and db.execute("UPDATE hotel SET free = free - 1 WHERE free > 0").rowcount:
        answer = "wait, then booked"
    return f"312 hears: {answer}. Rooms left empty: {get('free')}", get("free") == 0

def fuzzy_read(cure):
    db, get = rooms(5)
    price, version = get("price"), get("version")               # 313 shows its customer 480
    db.execute("UPDATE hotel SET price = 510, version = version + 1")
    if cure:
        ok = db.execute("UPDATE hotel SET free = free - 1 WHERE version = ?", (version,)).rowcount == 1
        return f"not booked, price is {get('price')} now: ask the customer", not ok and get("free") == 5
    db.execute("UPDATE hotel SET free = free - 1")
    return f"customer pays {price}, hotel charges {get('price')}", False

for name, trip in ("lost update", lost_update), ("dirty read", dirty_read), ("fuzzy read", fuzzy_read):
    for cure in False, True:
        text, right = trip(cure)
        assert right == cure
        print(f"{name:12} {'cured' if cure else 'plain'}  {text}")
