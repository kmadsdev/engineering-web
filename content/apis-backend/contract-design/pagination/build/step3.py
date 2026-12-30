import base64, hashlib, hmac, json, sys
from step2 import START, after

SECRET = b"only the server knows this"

def pack(place, query):                     # place and question, readable, plus a seal
    raw = json.dumps([1, place, query], separators=(",", ":")).encode()
    seal = hmac.new(SECRET, raw, hashlib.sha256).digest()[:12]
    return base64.urlsafe_b64encode(seal + raw).decode().rstrip("=")

def unpack(cursor, query):
    try:
        data = base64.urlsafe_b64decode(cursor + "=" * (-len(cursor) % 4))
    except ValueError:
        raise ValueError("400 this isn't a cursor")
    seal, raw = data[:12], data[12:]
    if not hmac.compare_digest(seal, hmac.new(SECRET, raw, hashlib.sha256).digest()[:12]):
        raise ValueError("400 this cursor was changed")
    version, *rest = json.loads(raw)
    if version != 1:                        # a newer format reads the old one too, as long as walks with it are running
        raise ValueError("400 this cursor has an unknown format")
    place, old_query = rest
    if old_query != query:
        raise ValueError("400 this cursor belongs to another question")
    return place

def list_orders(cursor=None, limit=10, query="created_at desc"):
    limit = max(1, min(limit, 100))
    rows = after(START if cursor is None else unpack(cursor, query), limit + 1)     # one more than asked for
    page, more = rows[:limit], len(rows) > limit
    return {"data": [{"id": id, "created_at": at} for at, id in page],
            "has_more": more, "next_cursor": pack(page[-1], query) if more else None}

if "answer" in sys.argv:                    # one whole answer, as a client gets it
    print(json.dumps(list_orders(list_orders(limit=2)["next_cursor"], limit=2), indent=1))
elif __name__ == "__main__":
    page2 = list_orders(list_orders()["next_cursor"])
    cursor = page2["next_cursor"]
    print("page 2 ends at", page2["data"][-1])
    print("cursor", cursor)
    print("holds ", base64.urlsafe_b64decode(cursor + "=" * (-len(cursor) % 4))[12:].decode())
    for name, bad in (("one letter changed", cursor[:-1] + "A"), ("invented", "page-3"), ("empty", "")):
        try:
            list_orders(bad)
        except ValueError as error:
            print(f"{name}: {error}")
    try:
        list_orders(cursor, query="total desc")
    except ValueError as error:
        print("other order:", error)
