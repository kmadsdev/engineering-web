"""The bytes of a small dict, read from memory. CPython 3.14, 64 bits, with the GIL: python3 dictdump.py"""
import ctypes, struct
d = {}
for number, name in ((2483, "Ana"), (9487, "Ben"), (7483, "Cleo"), (1483, "Dan"), (5480, "Eva")): d[number] = name
names = {id(name): name for name in d.values()}
numbers = {id(number): number for number in d}

def dump(title):
    used, _, keys = struct.unpack("QQQ", ctypes.string_at(id(d) + 16, 24))    # after the reference count and the type
    size = 32 + 8 + 5 * 24
    raw = ctypes.string_at(keys, size)
    refs, log2, log2_bytes, kind, version, usable, entries = struct.unpack("qBBBxIqq", raw[:32])
    print(f"{title}: {used} entries, table of {size} bytes")
    print(f"  0  {raw[:32].hex(' ', 8)}\n     references {refs}, 2^{log2} index slots, kind {kind}, usable {usable}, entries written {entries}")
    print(f" 32  {raw[32:40].hex(' ')}   index: {[i - 256 if i > 127 else i for i in raw[32:40]]}")
    for n in range(5):
        at = 40 + 24 * n
        h, k, v = struct.unpack("qQQ", raw[at:at + 24])
        print(f"{at:>3}  entry {n}: hash {raw[at:at + 8].hex(' ')} = {h:<5} key -> {numbers.get(k, '-'):<5} value -> {names.get(v, '-')}")

dump("five guests")
del d[7483]
dump("after del d[7483]")
print("places that CPython tries, 8 slots:")
for key in numbers.values():
    at, rest, path = key & 7, key, [key & 7]
    for _ in range(2):
        rest >>= 5
        at = (5 * at + rest + 1) & 7
        path.append(at)
    print(f"  {key}: {path}")
