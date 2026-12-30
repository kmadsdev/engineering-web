# Step 3: a reader that keeps what it doesn't know. Run: python3 step3.py
from step1 import get_varint
from step2 import NEW, OLD, WIRE, encode, order

class Kept(bytearray):                          # grows at its end, so many small pieces stay cheap
    __repr__ = lambda self: repr(bytes(self))

class Reader:
    def __init__(self, data, depth=0):
        self.data, self.pos, self.depth = data, 0, depth

    def varint(self):
        value, self.pos = get_varint(self.data, self.pos)
        return value

    def take(self, n):
        self.pos += n
        return self.data[self.pos - n:self.pos]

    def value(self, number, wire):              # the wire type alone says how long the value is
        if wire == 0:
            return self.varint()
        if wire == 2:
            return self.take(self.varint())
        if wire in (1, 5):
            return int.from_bytes(self.take(8 if wire == 1 else 4), "little")
        raise ValueError(f"wire type {wire}")

    def message(self, card, message=None):
        message = {} if message is None else message
        while self.pos < len(self.data):
            start = self.pos
            tag = self.varint()
            raw = self.value(tag >> 3, tag & 7)
            name, kind = card.get(tag >> 3, (None, None))
            one = kind[0] if isinstance(kind, list) else kind
            wire = 2 if isinstance(one, dict) else WIRE.get(one)
            if isinstance(kind, list) and wire != 2 and tag & 7 == 2:
                numbers = type(self)(raw)       # packed: one tag, one length, then all the numbers
                while numbers.pos < len(raw):
                    message.setdefault(name, []).append(self.read(one, numbers.value(1, wire), None))
            elif wire != tag & 7:               # not on this card: keep its bytes as they came
                message.setdefault("?", Kept()).extend(self.data[start:self.pos])
            elif isinstance(kind, list):
                message.setdefault(name, []).append(self.read(one, raw, {}))
            else:                               # a second one replaces the first, or is merged into it
                message[name] = self.read(one, raw, message.get(name))
        return message

    def read(self, kind, raw, before):
        if isinstance(kind, dict):
            return type(self)(raw, self.depth + 1).message(kind, before)
        if kind == "string":
            return raw.decode()
        if kind == "sint64":
            return raw >> 1 ^ -(raw & 1)
        if kind in ("int64", "int32"):          # cut to its size, the top bit is the sign
            bits = int(kind[3:])
            raw &= 2**bits - 1
            return raw - 2**bits if raw >> bits - 1 else raw
        return raw

if __name__ == "__main__":
    data = encode(NEW, order)
    seen = Reader(data).message(OLD)
    print("old card reads: ", {k: v for k, v in seen.items() if k not in ("items", "?")})
    print("and keeps:      ", seen["?"].hex(" "))
    passed_on = encode(OLD, seen)
    print("passed on:      ", len(passed_on), "bytes, unchanged:", passed_on == data)
    print("new card reads: ", Reader(passed_on).message(NEW)["created_at"])
