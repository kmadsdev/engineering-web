# The printer's "35 here, room for 0" and the call after it, byte by byte, with true checksums.
# Run: python3 wire.py
import socket
import struct

PRINTER, LAPTOP = ("10.20.0.20", 9100), ("10.20.0.10", 51000)
BRICK, ROOM, SCALE = 208_512, 30, 7                    # bytes, places on the board, agreed in the handshake
FIRST_LAPTOP, FIRST_PRINTER = 0x5EED1000, 0x0B0A2D00   # first sequence numbers of both sides


def checksum(segment):
    pseudo = socket.inet_aton(PRINTER[0]) + socket.inet_aton(LAPTOP[0]) + struct.pack(">BBH", 0, 6, len(segment))
    total = sum(struct.unpack(f">{(len(pseudo) + len(segment)) // 2}H", pseudo + segment))
    while total >> 16:
        total = (total & 0xFFFF) + (total >> 16)
    return ~total & 0xFFFF


def ack(landed, room, clock, echo):
    number = (FIRST_LAPTOP + 1 + landed * BRICK) % 2**32
    options = b"\x01\x01\x08\x0a" + struct.pack(">II", clock, echo)
    head = struct.pack(">HHIIBBHHH", PRINTER[1], LAPTOP[1], FIRST_PRINTER + 1, number, 8 << 4, 0x10, room * BRICK >> SCALE, 0, 0)
    raw = head + options
    return raw[:16] + struct.pack(">H", checksum(raw)) + raw[18:]


def show(name, raw):
    print(name)
    for i in range(0, len(raw), 16):
        print(f"  {i:2}  " + " ".join(raw[j:j + 2].hex() for j in range(i, min(i + 16, len(raw)), 2)))
    number, window = struct.unpack(">I", raw[8:12])[0], struct.unpack(">H", raw[14:16])[0]
    here = (number - FIRST_LAPTOP - 1) % 2**32
    print(f"  everything up to byte {here:,} is here, window field {window:,} x {1 << SCALE} = {window << SCALE:,} bytes")
    return window


if __name__ == "__main__":
    closed = show("35 here. Room for 0!", ack(35, 0, 700_583, 90_583))
    opened = show("35 here. Room for 30!", ack(35, ROOM, 706_783, 96_783))
    print(f"a capture without the handshake shows {opened:,} bytes, {opened / (opened << SCALE):.2%} of the truth")
    assert closed == 0 and opened << SCALE == ROOM * BRICK and opened == 48_870
