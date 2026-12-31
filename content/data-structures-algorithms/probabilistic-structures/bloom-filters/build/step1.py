# Step 1: a filter of 16 bits with two hashes.
import hashlib

bits = 0                                     # 16 places, all empty


def places(title):
    d = hashlib.blake2b(title.encode(), digest_size=16).digest()
    return [int.from_bytes(d[:8], "big") % 16, int.from_bytes(d[8:], "big") % 16]


def add(title):
    global bits
    for p in places(title):
        bits |= 1 << p                       # put a pin in, or leave the one that's there


def maybe(title):
    return all(bits >> p & 1 for p in places(title))


def show():                                  # place 0 on the left
    return "".join(str(bits >> p & 1) for p in range(16))


if __name__ == "__main__":
    for title in ("Winter Moon", "Salt Window", "Golden Radio"):
        add(title)
        print(f"add {title:13} places {places(title)!s:9} {show()}")
    for title in ("Winter Moon", "Blue Harbor", "Night Ferry"):
        print(f"ask {title:13} places {places(title)!s:9} {'maybe' if maybe(title) else 'certainly not'}")
