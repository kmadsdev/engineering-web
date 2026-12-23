# Step 5b: shipping lives across the street. Run: python3 step5.py
import json, os, subprocess, sys, tempfile, urllib.error, urllib.request
from shop import open_house, orders, stock
from step4 import deliver

def over_the_street(address_of_house):
    def send(order, address):
        body = json.dumps({"order": order, "address": address}).encode()
        call = urllib.request.Request(address_of_house, body, {"Content-Type": "application/json"})
        with urllib.request.urlopen(call, timeout=2) as answer:
            print(f"   note {order} handed over: {answer.status} {answer.read().decode()}")
    return send

def open_shipping(folder, port=0):
    house = subprocess.Popen([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "shipping_house.py"), folder, str(port)],
                             stdout=subprocess.PIPE, text=True)
    return house, int(house.stdout.readline())

def show(db):
    print(f"   stock {stock.left(db, 'key rack')}   orders {orders.count(db)}   notes open {len(orders.open_notes(db))}")

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as here, tempfile.TemporaryDirectory() as there:
        db = open_house(here, rooms=["stock", "orders"])   # no shipping in this house any more
        house, port = open_shipping(there)
        try:
            send = over_the_street(f"http://127.0.0.1:{port}/parcels")
            print("order 6001:", orders.place_with_note(db, 6001, "key rack", "Mill Lane 4")); show(db)
            deliver(db, send); show(db)
            house.kill(); house.wait()
            print("shipping is closed")
            print("order 6002:", orders.place_with_note(db, 6002, "key rack", "Station Road 9")); show(db)
            try:
                deliver(db, send)
            except urllib.error.URLError as error:
                print("   nobody there:", type(error.reason).__name__)
            house, port = open_shipping(there, port)
            print("shipping is open again")
            deliver(db, send); show(db)
        finally:
            house.kill(); house.wait()
            db.close()
