# Step 5: 14:03. The customer cancels while the packing station prints the label.
# Run: python3 step5.py label-first   or   cancel-first   or   twice   or   same-moment   or   careless
import json, os, sqlite3, sys, tempfile

CANCEL_FROM = ("placed", "paid", "picking")        # R6

def read(db):
    return db.execute("SELECT state FROM orders WHERE id = 7214").fetchone()[0]

def paid(db):
    return db.execute("SELECT paid FROM orders WHERE id = 7214").fetchone()[0]

def move(db, new, allowed):                        # look and change in ONE statement. 1 = done, 0 = too late
    marks = ",".join("?" * len(allowed))
    return db.execute(f"UPDATE orders SET state = ? WHERE id = 7214 AND state IN ({marks})", (new, *allowed)).rowcount

def station(db):
    if move(db, "packed", ("picking",)) or read(db) == "packed":    # packed already: the last try died before the printer
        return "prints the label"
    return "prints nothing, its screen says: put it back, " + read(db)

def answer(status, kind, body):
    text = json.dumps(body, indent=2)
    return f"HTTP/1.1 {status}\nContent-Type: {kind}\nContent-Length: {len(text)}\n\n{text}"

LATE = {"packed": ("R7", "Your parcel is packed. You can send it back free of charge."),
        "in the van": ("R7", "Your parcel is on its way. You can send it back free of charge."),
        "delivered": ("R15", "Your parcel has arrived. You can send it back free of charge."),
        "returned": ("R15", "Your parcel is back with us already.")}

def cancel(db):
    done = move(db, "canceled", CANCEL_FROM)       # R6
    state = read(db)
    if done or state == "canceled":                # R13: a second press gets the same answer, and nothing happens
        return answer("200 OK", "application/json", {"order": 7214, "state": "canceled", "refund": f"{paid(db)}.00 EUR"})
    return answer("409 Conflict", "application/problem+json", {
        "type": "https://mare.example/problems/too-late-to-cancel",
        "title": "This order can't be canceled any more", "status": 409,
        "detail": LATE[state][1], "rule": LATE[state][0], "state": state, "return_page": "/orders/7214/return"})

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, "orders.db")
        phone, pack = (sqlite3.connect(path, isolation_level=None) for _ in range(2))
        phone.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, state TEXT, paid INTEGER)")
        phone.execute("INSERT INTO orders VALUES (7214, 'picking', 73)")
        mode = sys.argv[1]
        if mode == "careless":                     # both look first and write later
            seen_by_phone, seen_by_station = read(phone), read(pack)
            if seen_by_station == "picking":
                pack.execute("UPDATE orders SET state = 'packed' WHERE id = 7214")
                print("station: prints the label")
            if seen_by_phone in CANCEL_FROM:
                phone.execute("UPDATE orders SET state = 'canceled' WHERE id = 7214")
                print("phone:   200 OK, 73.00 EUR go back")
        elif mode == "same-moment":                # both look first here too, but the one statement looks again
            print("the phone saw:", read(phone), "  the station saw:", read(pack))
            print("station:", station(pack))
            print("phone:  ", cancel(phone).splitlines()[0])
        elif mode == "twice":
            first, second = cancel(phone), cancel(phone)
            print(second)
            print("the same answer twice:", first == second)
        elif mode == "label-first":
            print("station:", station(pack))
            print(cancel(phone))
        else:
            print(cancel(phone))
            print("station:", station(pack))
        print("in the database:", read(phone))
        phone.close(); pack.close()
