# Exercise 3: a fingerprint that names its fields. Run: python3 answer_3.py
import hashlib
from step2 import ITEM, NEW, encode, order
from step4 import Strict

def unknown(part):                                      # looks inside items and other cards too
    if isinstance(part, dict):
        return part.get("?", b"") + b"".join(unknown(v) for v in part.values())
    return b"".join(map(unknown, part)) if isinstance(part, list) else b""

def fingerprint(message):
    if unknown(message):
        raise ValueError("unknown fields: " + unknown(message).hex(" "))
    facts = [message.get(name) for name in ("id", "status", "currency", "total")]    # None = isn't there
    facts += [[[i.get(name) for name in ("sku", "quantity", "unit_price")] for i in message.get("items", [])],
              message.get("created_at", {}).get("seconds")]
    return hashlib.sha256(repr(facts).encode()).hexdigest()[:12]

a = encode(NEW, order)
b = a[72:] + a[:72]                                     # the last field comes first
one, two = Strict(a).message(NEW), Strict(b).message(NEW)
print("hash of the bytes:  ", hashlib.sha256(a).hexdigest()[:12], hashlib.sha256(b).hexdigest()[:12])
print("hash of the fields: ", fingerprint(one), fingerprint(two))
assert fingerprint(one) == fingerprint(two)
newer = {**NEW, 5: ("items", [{**ITEM, 4: ("discount", "int64")}])}
cheaper = {**order, "items": [{**order["items"][0], "discount": 100}] + order["items"][1:]}
for title, data in ("a new field 7:      ", a + bytes.fromhex("38 01")), ("a new field in item:", encode(newer, cheaper)):
    try:
        print("NOT REFUSED", fingerprint(Strict(data).message(NEW)))
    except ValueError as error:
        print(title, error)
