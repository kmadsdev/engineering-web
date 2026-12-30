# Bytes on the wire. Run: python3 sizes.py values | order | numbers
import gzip, json, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step1 import put_varint
from step2 import NEW, encode, order

def as_json(o):
    return {"id": o["id"], "status": "paid", "currency": o["currency"], "total": o["total"], "items": o["items"],
            "created_at": "2026-03-14T09:%02d:%02dZ" % divmod(o["created_at"]["seconds"] - 1773478800, 60)}

def compact(x):
    return json.dumps(x, separators=(",", ":")).encode()

def zipped(data):
    return len(gzip.compress(data, 9, mtime=0))

if sys.argv[1:] == ["values"]:
    print("value                        varint  fixed32  fixed64  JSON digits")
    for n in 0, 48, 127, 128, 12990, 16383, 16384, 2**21, 2**28 - 1, 2**28, 2**32 - 1, 1773480413, 2**35, 2**56 - 1, 2**56, 2**63 - 1:
        print(f"{n:<28,}{len(put_varint(n)):7}{4 if n < 2**32 else '-':>9}{8:9}{len(str(n)):13}")
    print(f"{'-1 as int32 or int64':28}{len(put_varint(2**64 - 1)):7}{4:9}{8:9}{2:13}")
    print(f"{'-1 as sint32 or sint64':28}{len(put_varint(1)):7}{4:9}{8:9}{2:13}")

if sys.argv[1:] == ["numbers"]:
    for n in 1, 15, 16, 2047, 2048, 262143, 262144, 2**29 - 1:
        print(f"field {n:<12,} tag of {len(put_varint(n << 3))} bytes")

if sys.argv[1:] == ["order"]:
    random.seed(14)
    letters = "0123456789ABCDEFGHJKMNPQRSTVWXYZ"
    orders = []
    for _ in range(100):                                   # 100 orders with other ids, prices and times
        prices = [random.randrange(1000, 9900) for _ in range(3)]
        items = [dict(i, unit_price=p) for i, p in zip(order["items"], prices)]
        total = sum(i["quantity"] * i["unit_price"] for i in items)
        orders.append(dict(order, id="ord_" + "".join(random.choices(letters, k=8)), items=items,
                           total=max(total, 10000), created_at={"seconds": 1773478800 + random.randrange(3600)}))
    one = compact(as_json(order)), encode(NEW, order)
    many = compact({"data": [as_json(o) for o in orders]}), encode({1: ("data", [NEW])}, {"data": orders})
    assert len(one[0]) == 261 and len(one[1]) == 80 and len(many[0]) == 26210
    for title, (text, binary) in ("one order", one), ("100 orders", many):
        print(f"{title}: JSON {len(text)}, with gzip {zipped(text)}, protobuf {len(binary)}, with gzip {zipped(binary)}")
    names = sum(len(f'"{k}":') for o in [as_json(order), *order["items"]] for k in o)
    print(f"names in the JSON of one order: {names} bytes, tags in protobuf: {8 + 10} bytes")     # 8 in the order, 9 in the items, 1 in the time
