"""Exercise 1: "paid" (version 7) got stuck in the tray and arrives after version 8. Who packs a parcel?"""
from step1 import open_shop, post
def event(number, kind, version, status): return {"id": number, "type": kind, "data": {"order": "ord_7Q2M9KX4", "version": version, "status": status}}
PAID = event("evt_5C8W2NTR", "order.paid", 7, "paid")
CASES = [("canceled, then paid", event("evt_6D9X3PVS", "order.canceled", 8, "canceled"), 0),
         ("new address, then paid", event("evt_7F2Y4QWT", "order.address_changed", 8, "paid"), 1)]

def every_paid(shop, e, api): return e["type"] == "order.paid"
def ignores_older(shop, e, api): return newest(shop, e["data"]) and e["type"] == "order.paid"
def newest_state(shop, e, api): newest(shop, e["data"]); return shop["status"] == "paid"
def asks_the_api(shop, e, api): return api["status"] == "paid"
def newest(shop, data):
    if data["version"] <= shop.get("version", 0): return False
    shop.update(data); return True

print(f"{'rule':16}{CASES[0][0]:26}{CASES[1][0]}")
for rule in (every_paid, ignores_older, newest_state, asks_the_api):
    cells = []
    for _, other, right in CASES:
        shop, parcels = {}, []
        def on_event(e):
            if rule(shop, e, other["data"]) and not parcels: parcels.append(e["data"]["order"])      # never a second one
            return 200
        door = open_shop(on_event)
        for e in (other, PAID): assert post(f"http://127.0.0.1:{door.server_port}/", e) == 200
        cells.append(f"{len(parcels)} parcel{'s' * (len(parcels) != 1)}, {'right' if len(parcels) == right else 'WRONG'}")
    print(f"{rule.__name__:16}{cells[0]:26}{cells[1]}")
