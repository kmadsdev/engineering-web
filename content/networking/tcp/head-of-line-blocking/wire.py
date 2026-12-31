# The same piece of picture 4 in packet 40, once for TCP and once for QUIC: who can see which picture it is?
# Run: python3 wire.py
DATA = 1439                                           # bytes of the picture in each packet, so that 1,448 fill a TCP segment
PIECE = 7                                             # packet 40 holds the seventh piece of picture 4


def varint(n):                                        # RFC 9000, section 16: the first two bits give the length
    return bytes([n]) if n < 64 else (0x4000 | n).to_bytes(2, "big")


h2 = DATA.to_bytes(3, "big") + bytes([0, 0]) + (7).to_bytes(4, "big")          # length, type DATA, no flags, stream 7
quic = bytes([0x0E]) + varint(12) + varint((PIECE - 1) * DATA) + varint(DATA)  # STREAM with offset and length, stream 12
assert len(h2) == 9 and 39 * (9 + DATA) == 56472 and len(varint(8634)) == 2

print(f"TCP segment    bytes {39 * 1448 + 1:,} to {40 * 1448:,} of the connection. That's all the kernel knows")
print(f"  its content  {h2.hex(' ')} + {DATA:,} bytes of picture")
print(f"QUIC frame     {quic.hex(' ')} + {DATA:,} bytes of picture")
print(f"  read as      STREAM, stream {quic[1]}, offset {int.from_bytes(quic[2:4], 'big') & 0x3FFF:,}, length {int.from_bytes(quic[4:6], 'big') & 0x3FFF:,}")
print(f"  whole packet 28 (IP, UDP) + 11 (QUIC header) + {len(quic)} + {DATA:,} + 16 (seal) = {28 + 11 + len(quic) + DATA + 16:,} bytes")
