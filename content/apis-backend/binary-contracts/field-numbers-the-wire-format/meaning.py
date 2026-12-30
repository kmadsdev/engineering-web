# What the same bytes can mean. Run: python3 meaning.py absent | merge | hash | types
import hashlib, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step2 import NEW, body, encode, order
from step3 import Reader

def show(title, value):
    print(f"{title:34}{value}")

if sys.argv[1:] == ["absent"]:
    card = {4: ("total", "int64")}
    plain = lambda message: {k: v for k, v in message.items() if v != 0}    # implicit presence: a zero isn't sent
    show("plain field, total = 0", encode(card, plain({"total": 0})).hex(" ") or "(no bytes)")
    show("plain field, never set", encode(card, plain({})).hex(" ") or "(no bytes)")
    show("optional field, total = 0", encode(card, {"total": 0}).hex(" "))
    show("optional field, never set", encode(card, {}).hex(" ") or "(no bytes)")

if sys.argv[1:] == ["merge"]:
    card = {4: ("total", "int64"), 5: ("tags", ["string"]), 8: ("address", {1: ("street", "string"), 2: ("city", "string")})}
    first = encode(card, {"total": 12990, "tags": ["gift"], "address": {"street": "Mill Lane 4", "city": "Graz"}})
    second = encode(card, {"total": 9990, "tags": ["fragile"], "address": {"street": "Dock Road 1"}})
    both = Reader(first + second).message(card)
    for name in both:
        show(name, both[name])
    assert both["address"] == {"street": "Dock Road 1", "city": "Graz"} and both["total"] == 9990

if sys.argv[1:] == ["hash"]:
    a = encode(NEW, order)
    b = a[72:] + a[:72]                                   # field 6 first
    c = a.replace(bytes.fromhex("10 02 1a"), bytes.fromhex("10 82 00 1a"), 1)      # status 2 in two bytes
    for title, data in ("fields in order", a), ("field 6 first", b), ("status 2 written as 82 00", c):
        assert Reader(data).message(NEW) == order
        show(title, f"{len(data)} bytes, SHA-256 {hashlib.sha256(data).hexdigest()[:12]}")

if sys.argv[1:] == ["types"]:
    print("written as  read as          written                        read")
    for old, new, value in [("int64", "int32", 12990), ("int64", "int32", 3_000_000_000), ("int64", "sint64", 12990), ("int64", "sint64", 2495),
                            ("sint64", "int64", 12990), ("int64", "sint64", -1), ("int64", "fixed64", 12990)]:
        read = Reader(encode({4: ("total", old)}, {"total": value})).message({4: ("total", new)}).get("total")
        print(f"{old:12}{new:9}{value:15,}{'missing' if read is None else format(read, ','):>28}")
