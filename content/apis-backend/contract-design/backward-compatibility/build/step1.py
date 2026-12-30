# Step 1: six programs of strangers read the same order. Each has one job. Run: python3 step1.py
import json, struct
ITEMS = [{"sku": "MUG-01", "quantity": 2, "unit_price": 2495}, {"sku": "TEAPOT-03", "quantity": 1, "unit_price": 6500},
         {"sku": "TEA-12", "quantity": 1, "unit_price": 1500}]
SHOP = [dict(id=i, status=s, currency="EUR", total=12990, items=ITEMS, created_at=t) for i, s, t in
        [("ord_4C8R1TZ6", "open", "2026-03-14T09:20:11Z"), ("ord_7Q2M9KX4", "paid", "2026-03-14T09:26:53Z")]]

class Stop(Exception): "a reader that gives up and says so"

def abel(text):                                  # the 4th piece between commas, as `cut -d, -f4` does it
    return int(text.splitlines()[0].split(",")[3].split(":")[1])

def finn(text):                                  # the warehouse: two ways and no third
    return "wait" if json.loads(text)["status"] == "open" else "SHIP"

def helper(text):                                # the books: a card with 12, 8 and 3 characters and a number of 32 bits
    o = json.loads(text)
    card = struct.pack("<12s8s3si", o["id"].encode(), o["status"].encode(), o["currency"].encode(), o["total"])
    a, b, c, total = struct.unpack("<12s8s3si", card)
    return a.decode().rstrip("\0"), b.decode().rstrip("\0"), total

def dilnoza(text):                               # a class from 2016: these keys, these types, these values
    o = json.loads(text)
    form = dict(id=str, status=str, currency=str, total=int, items=list, created_at=str)
    for key in o.keys() ^ form.keys(): raise Stop(f"key {key}")
    for key in form:
        if type(o[key]) is not form[key]: raise Stop(f"type of {key}")
    if o["status"] not in ("open", "paid"): raise Stop(f"value {o['status']}")
    if o["created_at"][-1] != "Z": raise Stop("form of the date")
    return o["id"], o["status"], o["total"]

def lorenz(text):                                # the screen on the wall: the last one is the newest
    return json.loads(text)[-1]["id"]

def tourist(text):                               # the app: by name, only what it needs, and a plan for the unknown
    o = json.loads(text)
    return int(o["total"]), {"open": "open", "paid": "paid"}.get(o["status"], "see the shop")

READERS = [abel, finn, helper, dilnoza, lorenz, tourist]

if __name__ == "__main__":
    body = json.dumps(SHOP[1], separators=(",", ":"))
    print(len(body), "bytes:", body[:72], "...")
    for reader in READERS:
        text = json.dumps(SHOP) if reader is lorenz else body      # Lorenz asks for the list, the others for one order
        print(f"{reader.__name__:8}", reader(text))
