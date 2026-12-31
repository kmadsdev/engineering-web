"""The receipt for order 7001 as AMQP 0-9-1 frames and as an SQS answer. Run: python3 wire.py
Layout: AMQP 0-9-1 specification, 2.3.5 and 4.2.6. SQS: field names of the API reference, the receipt handle is its sample, cut."""
import hashlib, json
from struct import pack
BODY = b'{"order":7001,"kind":"receipt"}'
short = lambda s: bytes([len(s)]) + s.encode()                     # one byte of length, then the text
frame = lambda kind, channel, payload: pack(">BHI", kind, channel, len(payload)) + payload + b"\xce"
def deliver(tag, again):                                           # basic = class 60, deliver = method 60
    return frame(1, 1, pack(">HH", 60, 60) + short("w-a") + pack(">Q?", tag, again) + short("") + short("receipts"))
def header(body):                                                  # flags: bit 15 content-type, 12 delivery-mode, 7 message-id
    return frame(2, 1, pack(">HHQH", 60, 0, len(body), 1 << 15 | 1 << 12 | 1 << 7)
                 + short("application/json") + b"\x02" + short("7001"))
ack = lambda tag, multiple=False: frame(1, 1, pack(">HHQ?", 60, 80, tag, multiple))
def dump(name, data):
    print(f"{name}, {len(data)} bytes")
    for i in range(0, len(data), 16):
        row = data[i:i + 16]
        print(f"  {i:02x}  {row.hex(' '):<47}  {''.join(chr(c) if 32 <= c < 127 else '.' for c in row)}")
if __name__ == "__main__":
    parts = [deliver(1, False), header(BODY), frame(3, 1, BODY)]
    for name, data in zip(("basic.deliver", "content header", "body"), parts): dump(name, data)
    dump("basic.ack", ack(1))
    a, b = deliver(1, False), deliver(1, True)
    print("second delivery, on the channel of worker B: byte", [i for i in range(len(a)) if a[i] != b[i]][0], "is 01 instead of 00")
    total = sum(map(len, parts))
    print(f"delivery {total} bytes, {total - len(BODY)} of them around the body. ack {len(ack(1))} bytes")
    assert len(ack(1)) == 7 + 2 + 2 + 8 + 1 + 1 == 21
    assert len(a) == 7 + 4 + 4 + 8 + 1 + 1 + 9 + 1 == 35
    print(json.dumps({"Messages": [{"MessageId": "219f8380-5770-4cc2-8c3e-5c715e145f5e", "ReceiptHandle": "AQEBaZ+j5qUoOAox...Ws7q",
          "MD5OfBody": hashlib.md5(BODY).hexdigest(), "Body": BODY.decode(), "Attributes": {"ApproximateReceiveCount": "1"}}]}, indent=1))
