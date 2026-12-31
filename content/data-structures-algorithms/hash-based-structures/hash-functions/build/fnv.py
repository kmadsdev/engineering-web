# Step 3: the same idea with 64 bits, as real programs use it. Run: python3 fnv.py
MASK = 2**64 - 1                        # "keep the last three digits" becomes "keep the last 64 bits"

def fnv1a(data):                        # data: bytes
    h = 0xcbf29ce484222325              # the official start value
    for byte in data:
        h = (h ^ byte) * 0x100000001b3 & MASK
    return h

def finish(h):                          # the finalizer of MurmurHash3
    h ^= h >> 33
    h = h * 0xff51afd7ed558ccd & MASK
    h ^= h >> 33
    h = h * 0xc4ceb9fe1a85ec53 & MASK
    h ^= h >> 33
    return h

if __name__ == "__main__":
    assert fnv1a(b"") == 0xcbf29ce484222325 and fnv1a(b"a") == 0xaf63dc4c8601ec8c
    for name in ("Anna", "Anne"):
        h = fnv1a(name.encode("utf-8"))
        print(f"{name}  fnv1a {h:016x}   finish {finish(h):016x}")
