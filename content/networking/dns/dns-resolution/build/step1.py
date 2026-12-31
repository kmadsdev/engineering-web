# Step 1: a DNS question made by hand, and taken apart again.
# Run: python3 step1.py
import struct

def put_name(name):
    out = b""
    for label in name.rstrip(".").split(".") if name.rstrip(".") else []:
        raw = label.encode("ascii")
        if not 1 <= len(raw) <= 63:
            raise ValueError("a label has 1 to 63 characters")
        out += bytes([len(raw)]) + raw              # one length byte, then the letters
    if len(out) > 254:
        raise ValueError("a name has at most 255 bytes")
    return out + b"\0"                              # length 0: the root, the end of every name

def question(number, name, kind=1, recurse=True):
    header = struct.pack(">6H", number, 0x0100 if recurse else 0, 1, 0, 0, 0)
    return header + put_name(name) + struct.pack(">2H", kind, 1)      # kind 1 = A, class 1 = internet

def show(message):
    for at in range(0, len(message), 16):
        part = message[at:at + 16]
        print(f"{at:3}  {part.hex(' '):47}  " + "".join(chr(b) if 32 < b < 127 else "." for b in part))

if __name__ == "__main__":
    q = question(0x1a2b, "www.photos.example")
    show(q)
    assert len(q) == 12 + 20 + 4 == 36
    print(len(q), "bytes: 12 header + 20 name + 4 kind and class")
