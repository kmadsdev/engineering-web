# Step 2: cards, and a writer that fills them in. Run: python3 step2.py
from step1 import put_varint

SEED = {1: ("order", "int64"), 2: ("seed", "int64"), 3: ("sacks", "int64"),
        4: ("price", "int64"), 5: ("station", "int64")}          # Wilma's card
ITEM = {1: ("sku", "string"), 2: ("quantity", "int64"), 3: ("unit_price", "int64")}
TIME = {1: ("seconds", "int64")}
OLD = {1: ("id", "string"), 2: ("status", "int64"), 3: ("currency", "string"),
       4: ("total", "int64"), 5: ("items", [ITEM])}              # [X] = may stand there many times
NEW = {**OLD, 6: ("created_at", TIME)}                           # the card of this year
WIRE = {"int64": 0, "int32": 0, "sint64": 0, "fixed64": 1, "string": 2, "bytes": 2, "fixed32": 5}

def body(kind, value):
    if isinstance(kind, dict):                                   # a card inside the card
        kind, value = "bytes", encode(kind, value)
    if kind == "string":
        kind, value = "bytes", value.encode()
    if kind == "bytes":
        return put_varint(len(value)) + value
    if kind in ("fixed32", "fixed64"):
        return value.to_bytes(int(kind[5:]) // 8, "little")
    if kind == "sint64":
        value = value * 2 if value >= 0 else -value * 2 - 1
    return put_varint(value & 2**64 - 1)                         # -1 becomes 64 ones

def encode(card, message):
    out = b""
    for number, (name, kind) in sorted(card.items()):
        if name in message:
            many = isinstance(kind, list)
            for value in message[name] if many else [message[name]]:
                one = kind[0] if many else kind
                out += put_varint(number << 3 | (2 if isinstance(one, dict) else WIRE[one]))
                out += body(one, value)
    return out + message.get("?", b"")                           # "?" is for step 3

wilma = {"order": 817, "seed": 12, "sacks": 20, "price": 12990, "station": 48}
order = {"id": "ord_7Q2M9KX4", "status": 2, "currency": "EUR", "total": 12990, "items": [
    {"sku": "MUG-01", "quantity": 2, "unit_price": 2495},
    {"sku": "TEAPOT-03", "quantity": 1, "unit_price": 6500},
    {"sku": "TEA-12", "quantity": 1, "unit_price": 1500}], "created_at": {"seconds": 1773480413}}

if __name__ == "__main__":
    print("Wilma's telegram,", len(encode(SEED, wilma)), "bytes:", encode(SEED, wilma).hex(" "))
    data = encode(NEW, order)
    assert len(data) == 80
    print("the order,", len(data), "bytes:")
    for i in range(0, len(data), 16):
        print(f"{i:3}  {data[i:i + 16].hex(' ')}")
