# Step 1: nine bytes in front of each piece. Run: python3 step1.py
import struct

DATA, HEADERS, RST_STREAM, SETTINGS, PING, GOAWAY, WINDOW_UPDATE, CONTINUATION = 0, 1, 3, 4, 6, 7, 8, 9
END_STREAM, END_HEADERS, ACK = 1, 4, 1


def frame(kind, flags, stream, payload=b""):
    return struct.pack(">I", len(payload))[1:] + struct.pack(">BBI", kind, flags, stream) + payload


def cut(buffer):
    """Takes all complete frames off the front of a bytearray and leaves the rest."""
    while len(buffer) >= 9:
        size = int.from_bytes(buffer[:3], "big")
        if len(buffer) < 9 + size:
            return
        kind, flags, stream = struct.unpack(">BBI", buffer[3:9])
        payload = bytes(buffer[9:9 + size])
        del buffer[:9 + size]
        yield kind, flags, stream & 0x7FFFFFFF, payload


if __name__ == "__main__":
    ana, ben = frame(DATA, END_STREAM, 3, b"a cat"), frame(DATA, 0, 1, b"page 1 of the catalog")
    print("Ana's piece:", ana.hex(" "))
    line, buffer = ben + ana, bytearray()
    for i in range(0, len(line), 10):                    # the network cuts where it likes
        buffer += line[i:i + 10]
        for kind, flags, stream, payload in cut(buffer):
            print(f"after {min(i + 10, len(line))} bytes: stream {stream}, flags {flags}, {payload}")
