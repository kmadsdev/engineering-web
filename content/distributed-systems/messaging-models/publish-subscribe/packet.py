# Builds an MQTT 5 PUBLISH packet and takes it apart again. Run: python3 packet.py [odd]
import sys

def length(n):                                     # 7 bits per byte, the top bit says "one more byte follows"
    if not 0 <= n <= 268_435_455:
        raise ValueError("a packet has at most 268,435,455 bytes after this field")
    out = bytearray()
    while True:
        n, low = divmod(n, 128)
        out.append(low | (128 if n else 0))
        if not n:
            return bytes(out)

def build(topic, payload, packet_id, retain=False):
    name = topic.encode()
    body = len(name).to_bytes(2, "big") + name + packet_id.to_bytes(2, "big") + b"\x00" + payload
    return bytes([3 << 4 | 1 << 1 | retain]) + length(len(body)) + body

def parse(raw):
    def take(n, what):
        nonlocal at
        if at + n > len(raw):
            raise ValueError(f"cut off inside the {what}")
        at += n
        return raw[at - n:at]

    def varint(what):
        value = 0
        for i in range(4):
            byte = take(1, what)[0]
            value |= (byte & 127) << 7 * i
            if byte < 128:
                if i and byte == 0:
                    raise ValueError(f"{what} is longer than needed")
                return value
        raise ValueError(f"{what} has more than 4 bytes")

    at = 0
    first = take(1, "first byte")[0]
    if first >> 4 != 3:
        raise ValueError(f"type {first >> 4}, PUBLISH is 3")
    qos = first >> 1 & 3
    if qos == 3 or (first & 8 and not qos):
        raise ValueError("no such flags")
    rest = varint("length")
    if rest != len(raw) - at:
        raise ValueError(f"length says {rest}, {len(raw) - at} bytes follow")
    topic = take(int.from_bytes(take(2, "topic length"), "big"), "topic").decode()   # bad UTF-8 is a ValueError too
    if not topic or set(topic) & set("+#\0"):
        raise ValueError(f"not a topic name: {topic!r}")
    packet_id = int.from_bytes(take(2, "packet id"), "big") if qos else None
    if packet_id == 0:
        raise ValueError("packet id 0")
    take(varint("properties length"), "properties")
    return {"retain": bool(first & 1), "qos": qos, "topic": topic, "packet id": packet_id, "payload": raw[at:]}

if __name__ == "__main__":
    good = build("order/paid", b'{"order":7001,"status":"paid"}', packet_id=17)
    if sys.argv[1:] == ["odd"]:
        cases = {"empty": b"", "one byte missing": good[:-1], "one byte more": good + b"!", "wildcard": build("order/#", b"", 1),
                 "no topic": build("", b"", 1), "endless length": b"\x32\xff\xff\xff\xff\x01", "QoS 3": b"\x36" + good[1:],
                 "another type": b"\x82" + good[1:], "bad UTF-8": b"\x32\x05\x00\x01\xff\x00\x01"}
        for name, raw in cases.items():
            try:
                print(f"{name:17} ACCEPTED {parse(raw)}")
            except ValueError as error:
                print(f"{name:17} refused: {error}")
    elif sys.argv[1:]:
        sys.exit("usage: python3 packet.py [odd]")
    else:
        for i in range(0, len(good), 16):
            row = good[i:i + 16]
            print(f"{i:02x}  {row.hex(' '):47}  {''.join(chr(b) if 32 <= b < 127 else '.' for b in row)}")
        for name, value in parse(good).items():
            print(f"{name:9}  {value}")
