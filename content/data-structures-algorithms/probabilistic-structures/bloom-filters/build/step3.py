# Step 3: send a filter to another computer, and join two filters into one.
import struct

from step2 import Bloom

HEAD = ">4sQBQ"                              # name of the format, bits, hashes, a sample of the places


def sample(f):
    return f.places("Zoë")[-1]               # a letter outside of plain English, or mistakes stay hidden


def save(f):
    return struct.pack(HEAD, b"BLM1", f.bits, f.hashes, sample(f)) + f.data


def load(raw, kind=Bloom):
    size = struct.calcsize(HEAD)
    if len(raw) < size:
        raise ValueError("cut off")
    name, bits, hashes, expected = struct.unpack(HEAD, raw[:size])
    if name != b"BLM1":
        raise ValueError("another format")
    if bits < 1 or hashes < 1 or len(raw) - size != (bits + 7) // 8:
        raise ValueError("size doesn't fit")
    f = kind.__new__(kind)
    f.bits, f.hashes, f.data = bits, hashes, bytearray(raw[size:])
    if sample(f) != expected:
        raise ValueError("made with another hash")
    return f


def union(f, g):
    if (f.bits, f.hashes) != (g.bits, g.hashes):
        raise ValueError("different sizes can't be joined")
    both = load(save(f))
    both.data = bytearray(x | y for x, y in zip(f.data, g.data))
    return both


class Latin(Bloom):                          # a program that stores the same letters as other bytes
    def places(self, key):
        return super().places(key.encode("latin-1").decode("utf-8", "replace"))


if __name__ == "__main__":
    north, south = Bloom(20_000, 0.01), Bloom(20_000, 0.01)
    for i in range(10_000):
        north.add(f"record {i}")
        south.add(f"record {i + 10_000}")
    raw = save(south)
    print("sent:", raw[:21].hex(" "), f"+ {len(raw) - 21:,} bytes")
    both = union(north, load(raw))
    at_once = Bloom(20_000, 0.01)
    for i in range(20_000):
        at_once.add(f"record {i}")
    print("joined equals the filter of all 20,000:", both.data == at_once.data)
    print("Latin puts Night Ferry in the same places:", Latin(20_000, 0.01).places("Night Ferry") == north.places("Night Ferry"))
    for text, broken, kind in (("cut off", raw[:-1], Bloom), ("read by Latin", raw, Latin)):
        try:
            load(broken, kind)
        except ValueError as e:
            print(f"{text}: refused, {e}")
