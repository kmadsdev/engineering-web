# Step 2: the register of one town. It reads a question and answers with bytes.
# Run: python3 step2.py
import struct
from step1 import put_name, question, show

A, NS, CNAME, SOA = 1, 2, 5, 6
NAMES = {A: "A", NS: "NS", CNAME: "CNAME", SOA: "SOA"}

def get_name(msg, at):
    """Reads a name. Two set bits mean: go on reading at this earlier place."""
    labels, after, limit = [], None, at
    while True:
        n = msg[at]
        if n >= 0xC0:                                   # a pointer: 14 bits of offset
            to = struct.unpack(">H", msg[at:at + 2])[0] & 0x3FFF
            after = after or at + 2
            if to >= limit:
                raise ValueError("a pointer must go back")      # or two could point at each other forever
            at = limit = to
        elif n > 63:
            raise ValueError("unknown label")
        elif n == 0:
            return ".".join(labels).lower(), after or at + 1
        else:
            raw = msg[at + 1:at + 1 + n]
            if b"." in raw:
                raise ValueError("a dot inside a label")    # or one label would look like two
            labels.append(raw.decode("ascii"))
            at += 1 + n
            if sum(map(len, labels)) + len(labels) > 254:
                raise ValueError("name too long")

def put_value(kind, value, places=None, at=0):
    if kind == A:
        return bytes(int(x) for x in value.split("."))
    if kind == SOA:                                     # server, mailbox, serial, 3 times, seconds for a "no"
        return put_name(value[0]) + put_name("admin." + value[0]) + struct.pack(">5I", 7, 7200, 900, 604800, value[1])
    return short(value, places, at)

def short(name, places, at):
    """Writes a name, and points back if its end stands in the message already."""
    labels, out = name.split("."), b""
    for i in range(len(labels)):
        rest = ".".join(labels[i:])
        if rest in places:
            return out + struct.pack(">H", 0xC000 | places[rest])
        places[rest] = at + len(out)
        out += put_name(labels[i])[:-1]
    return out + b"\0"

def answer(number, name, kind, flags, sections):
    """sections: three lists (answer, authority, additional) of (name, kind, seconds, value)"""
    msg = struct.pack(">6H", number, flags, 1, *map(len, sections))
    places, labels, at = {}, name.split("."), 12
    for i, label in enumerate(labels):
        places[".".join(labels[i:])] = at
        at += 1 + len(label)
    msg += put_name(name) + struct.pack(">2H", kind, 1)
    for owner, k, seconds, value in sum(sections, []):
        msg += short(owner, places, len(msg)) + struct.pack(">2HI", k, 1, seconds)
        body = put_value(k, value, places, len(msg) + 2)
        msg += struct.pack(">H", len(body)) + body
    return msg

def read(msg):
    try:
        number, flags, *counts = struct.unpack(">6H", msg[:12])
        if counts[0] != 1:
            raise ValueError("one question, please")
        name, at = get_name(msg, 12)
        kind, _ = struct.unpack(">2H", msg[at:at + 4])
        at, sections = at + 4, []
        for count in counts[1:]:
            sections.append([])
            for _ in range(count):
                owner, at = get_name(msg, at)
                k, _, seconds, size = struct.unpack(">2HIH", msg[at:at + 10])
                at += 10
                raw, value = msg[at:at + size], None
                if len(raw) < size:
                    raise ValueError("cut off")
                if k == A and size == 4:
                    value = ".".join(map(str, raw))
                elif k in (NS, CNAME):
                    value = get_name(msg, at)[0]
                elif k == SOA:
                    value = (get_name(msg, at)[0], struct.unpack(">I", raw[-4:])[0])
                sections[-1].append((owner, k, seconds, value))
                at += size
        return dict(number=number, flags=flags, code=flags & 15, name=name, kind=kind,
                    answer=sections[0], authority=sections[1], extra=sections[2])
    except (IndexError, struct.error, UnicodeDecodeError) as e:
        raise ValueError(f"not a DNS message: {e}")

class Zone:
    def __init__(self, name, records, no=60):
        self.name, self.records, self.no = name, records, no      # records: (name, kind, seconds, value)

    def find(self, name, kind):
        return [r for r in self.records if r[0] == name and r[1] == kind]

    def reply(self, msg):
        q = read(msg)
        if q["flags"] & 0x8000:
            raise ValueError("an answer, not a question")   # two servers would answer each other forever
        number, name, kind = q["number"], q["name"], q["kind"]
        if not (name == self.name or name.endswith("." + self.name) or self.name == ""):
            return answer(number, name, kind, 0x8005, [[], [], []])          # code 5: refused, not my town
        labels = name.split(".")
        for i in range(len(labels) - 1, -1, -1):                             # does a part of it have its own office?
            below = ".".join(labels[i:])
            ns = self.find(below, NS) if below != self.name else []
            if ns:
                glue = [r for n in ns for r in self.find(n[3], A)]
                return answer(number, name, kind, 0x8000, [[], ns, glue])
        soa = [(self.name, SOA, self.no, ("ns." + self.name if self.name else "ns", self.no))]
        found = self.find(name, kind) or self.find(name, CNAME)
        if found:
            return answer(number, name, kind, 0x8400, [found, [], []])       # 4 = "I'm the owner of this"
        exists = any(r[0] == name or r[0].endswith("." + name) for r in self.records)
        return answer(number, name, kind, 0x8400 if exists else 0x8403, [[], soa, []])     # code 3: no such name

OLDTOWN = Zone("photos.example", [
    ("www.photos.example", A, 300, "198.51.100.80"),
    ("api.photos.example", A, 300, "198.51.100.81"),
    ("shop.photos.example", CNAME, 300, "www.photos.example"),
])

if __name__ == "__main__":
    yes = OLDTOWN.reply(question(0x1a2b, "www.photos.example", recurse=False))
    show(yes)
    print(len(yes), "bytes:", read(yes)["answer"][0])
    assert len(yes) == 36 + 2 + 10 + 4 == 52
    no = read(OLDTOWN.reply(question(0x1a2c, "mirko.photos.example", recurse=False)))
    print("mirko: code", no["code"], "good for", no["authority"][0][3][1], "s")
