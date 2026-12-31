# wire.py: what a client of etcd really sends for a lease of 10 s. Field numbers from etcd's rpc.proto.
def number(n):                                    # protobuf: 7 bits per byte, the top bit says "more follows"
    out = b""
    while n > 127:
        out, n = out + bytes([n & 127 | 128]), n >> 7
    return out + bytes([n])


def frame(name, *fields):                         # gRPC: 1 byte "not compressed", 4 bytes length
    body = b"".join(number(no << 3) + number(value) for no, value in fields)
    raw = b"\0" + len(body).to_bytes(4, "big") + body
    print(f"{name:<22} {len(raw):2} bytes  {raw.hex(' ')}")
    return raw


ID = 0x32695410DCC0CA06
assert frame("LeaseGrantRequest", (1, 10)) == bytes.fromhex("00 00000002 080a")
frame("LeaseKeepAliveRequest", (1, ID))
