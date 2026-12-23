# What really goes over the wire for order 8 412 907: python3 wire.py message | reversal | file
import hashlib, hmac, json, sys
def message():
    body = json.dumps({"id": "evt_1", "type": "payment.succeeded", "created": 1797267630,
                       "data": {"id": "pay_88", "order": "8412907", "amount": 4290, "currency": "eur", "status": "succeeded"}}, separators=(",", ":"))
    mac = hmac.new(b"whsec_odette", f"1797267630.{body}".encode(), hashlib.sha256).hexdigest()
    print(f"POST /skiff HTTP/1.1\nHost: flowers.example\nContent-Type: application/json\nContent-Length: {len(body)}")
    print(f"Skiff-Signature: t=1797267630,v1={mac}\n\n{body}")
def reversal():
    original = "0100" + "000088" + "1214170000" + "00000012345" + "0" * 11
    fields = {2: ("16", "4111111111111111", "card"), 3: ("", "000000", "purchase"), 4: ("", "000000004290", "42.90, in cents"),
              7: ("", "1214170031", "14 December, 17:00:31 UTC"), 11: ("", "000088", "running number of the call"),
              32: ("05", "12345", "who asks: Skiff's number at Alder"), 37: ("", "008412907001", "order 8412907, attempt 1"),
              42: ("", "SKIFF-FLOWERS01", "the shop"), 49: ("", "978", "EUR"), 90: ("", original, "which call to undo")}
    bits = sum(1 << (128 - n) for n in [1, *fields])
    print("type    0400\nbitmap ", f"{bits:032X}"[:16], f"{bits:032X}"[16:])
    text = "0400" + f"{bits:032X}"
    for n, (length, value, words) in fields.items():
        text += length + value; print(f"{n:<7} {length:2} {value:43} {words}")
    assert len(original) == 42 and f"{bits:032X}"[16:] == f"{1 << (128 - 90):016X}"
    print(len(text), "characters in all:"); print(text[:78]); print(text[78:])
def file():
    names = "Company,Merchant,PSP Reference,Merchant Reference,Method,Created,Zone,Type,Modification Ref,Currency,Gross Debit,Gross Credit,Rate,Net Currency,Net Debit,Net Credit,Commission,Markup,Scheme Fees,Interchange"
    line = "Skiff,Flowers,ALD7700000000088,8412907-1,visa,2026-12-14 17:00:00,UTC,Settled,ALD7700000000088,EUR,,42.90,1,EUR,,42.69,,0.02,0.06,0.13"
    print(line)
    row = dict(zip(names.split(","), line.split(",")))
    for name in ("Merchant Reference", "Type", "Gross Credit", "Markup", "Scheme Fees", "Interchange", "Net Credit"): print(f"  {name:19}{row[name]}")
    cents = lambda name: round(float(row[name]) * 100)
    assert cents("Gross Credit") - cents("Markup") - cents("Scheme Fees") - cents("Interchange") == cents("Net Credit")
{"message": message, "reversal": reversal, "file": file}[sys.argv[1]]()
