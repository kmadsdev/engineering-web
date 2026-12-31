# One figure in memory: as an object with a chain of parents, and as rows in three arrays.
#   python3 chain.py        who answers which call
#   python3 chain.py rows   the bytes of the same four figures
import struct, sys
from wishes import Winged

def chain():
    croc = Winged(); croc.x, croc.y = 3.0, 4.0
    print("its own fields:", vars(croc))
    print("searched in this order:", " > ".join(c.__name__ for c in type(croc).__mro__))
    for ability in ("walk", "fly", "swim", "shoot"):
        have = [c.__name__ for c in type(croc).__mro__ if ability in vars(c)]
        print(f"  {ability:5} {'found in ' + have[0] if have else 'nowhere: AttributeError'}"
              + (f", hidden: {have[1]}" if len(have) > 1 else ""))

def rows():
    names = ["duck", "rubber duck", "winged crocodile", "drone"]
    position = b"".join(struct.pack("<ff", *p) for p in [(1, 1), (2, 1), (3, 4), (5, 5)])
    wings = b"".join(struct.pack("<If", *w) for w in [(0, 2.0), (2, 1.5), (3, 8.0)])
    weapon = struct.pack("<II", 3, 2)
    for title, data in (("position: x, y", position), ("wings: figure, speed", wings), ("weapon: figure, shots", weapon)):
        print(f"{title}   ({len(data)} bytes)")
        for i in range(0, len(data), 8): print(f"  {i:02x}  {data[i:i+4].hex(' ')}  {data[i+4:i+8].hex(' ')}")
    flies = {struct.unpack_from("<I", wings, i)[0] for i in range(0, len(wings), 8)}
    print("can fly:", ", ".join(n for i, n in enumerate(names) if i in flies))
    more = wings + struct.pack("<If", 1, 0.5)
    print(f"the rubber duck gets a propeller: wings {len(wings)} -> {len(more)} bytes, no new class")

rows() if sys.argv[1:] == ["rows"] else chain()
